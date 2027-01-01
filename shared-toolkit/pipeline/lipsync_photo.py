#!/usr/bin/env python3
"""멈춘 사진 한 장에 녹음에 맞는 입 모양을 만든다. LatentSync 1.5, 그래픽카드 없어도 됨(느림). 무료.

사용:
  python3 lipsync_photo.py --ls-src <LatentSync 코드 폴더> --unet <unet 파일.pt> --vae <VAE 폴더> --whisper <whisper 폴더> \
      <사진.png> <얼굴점.npy> <문장.wav> <나올 폴더> [--steps 10] [--guidance 2.3] [--only 묶음번호]

  나오는 것: <나올 폴더>/000.png, 001.png ... (256x256 얼굴, 초당 25장), src.png, m.npy(사진에 되붙일 자리)
  그다음 lipsync_paste.py 로 사진에 되붙여 영상을 만든다.
  --steps 10, --guidance(말 강도) 2.3 이 민이 편에서 쓴 값. 16장(0.64초)에 약 80초(CPU 4개).
  --only: 16장 묶음 하나만 다시 만들 때. 이미 있는 장은 건너뛴다.

준비(처음 한 번):
  1) git clone https://github.com/bytedance/LatentSync  → --ls-src
  2) 허깅페이스 ByteDance/LatentSync-1.5 의 unet 파일  → --unet
  3) VAE(diffusers 형식 폴더), whisper tiny(transformers 형식 폴더)는 LatentSync 설명서가 안내하는 판을 받는다 → --vae, --whisper
  4) 얼굴 점: face_points.py 로 만든 .npy
  5) pip install -r ../install/requirements-ai.txt (그리고 LatentSync 의 requirements.txt)
원본: 1번 저장소 episodes/공공기관이전_티어표/조립/전체/lip.py (작업 폴더 경로를 인자로 바꿨음)
"""
import json, os, sys, time, types
import numpy as np


def opt(name, default=None):
    if name in sys.argv:
        i = sys.argv.index(name); v = sys.argv[i + 1]; del sys.argv[i:i + 2]; return v
    return default


def main():
    R = opt("--ls-src"); UNET = opt("--unet"); VAE = opt("--vae"); WH = opt("--whisper")
    ST = int(opt("--steps", 10)); GS = float(opt("--guidance", 2.3)); ONLY = opt("--only")
    ONLY = int(ONLY) if ONLY is not None else None
    if not all([R, UNET, VAE, WH]) or len(sys.argv) != 5:
        print(__doc__); sys.exit(2)
    photo, points, audio, od = sys.argv[1:5]
    sys.path[:0] = [R, os.path.dirname(os.path.abspath(__file__))]
    import torch, _wav
    from PIL import Image
    k = types.ModuleType("latentsync.utils.util"); k.zero_rank_log = lambda *a, **b: None
    import latentsync, latentsync.utils  # noqa: F401
    sys.modules["latentsync.utils.util"] = k
    from diffusers import AutoencoderKL, DDIMScheduler
    from latentsync.models.unet import UNet3DConditionModel
    from omegaconf import OmegaConf
    from transformers import WhisperModel, WhisperFeatureExtractor
    torch.set_num_threads(4); torch.set_grad_enabled(False)

    wm = WhisperModel.from_pretrained(WH).encoder.eval(); fe = WhisperFeatureExtractor.from_pretrained(WH); last = []
    wm.layers[-1].register_forward_hook(lambda m, i, o: last.append(o[0] if isinstance(o, tuple) else o))
    T = np.array([[17, 20], [58, 20], [37.5, 40]]) * 2.8

    def mat(p):
        a, b = T - T.mean(0), p - p.mean(0); d = (a * a).sum(); c = (a * b).sum() / d
        s = (a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]).sum() / d; Q = np.array([[c, -s], [s, c]])
        return Q @ np.diag([210 / 256, 280 / 256]), p.mean(0) - Q @ T.mean(0)

    mk = torch.from_numpy(np.asarray(Image.open(R + "/latentsync/utils/mask.png").convert("L").resize((256, 256), Image.LANCZOS)).copy() / 255.).float()[None]
    c = OmegaConf.load(R + "/configs/unet/stage2.yaml"); u = UNet3DConditionModel(**OmegaConf.to_container(c.model)).eval()
    sd = torch.load(UNET, map_location="cpu", mmap=True, weights_only=False); print(u.load_state_dict(sd.get("state_dict", sd), strict=False)); del sd
    BF = torch.bfloat16; u = u.to(BF)
    vae = AutoencoderKL.from_pretrained(VAE).eval().to(BF)
    sc = DDIMScheduler.from_config(json.load(open(R + "/configs/scheduler_config.json")))
    z0 = torch.randn(1, 4, 1, 32, 32, generator=torch.Generator().manual_seed(1247))
    enc = lambda q: vae.encode(q.to(BF)).latent_dist.mode().float().mul(.18215).permute(1, 0, 2, 3)[None].expand(-1, -1, 16, -1, -1)

    os.makedirs(od, exist_ok=True)
    x, sr = _wav.read(audio); a = _wav.to16k(x, sr); n = len(a)
    N = int(np.ceil(n / 16000 * 25)); L = int(n / 16000 * 50)
    last.clear(); hs = list(wm(fe(a, sampling_rate=16000, return_tensors="pt").input_features, output_hidden_states=True).hidden_states)
    hs[-1] = last[0].reshape(hs[0].shape); h = torch.stack(hs, 2)[0, :L]
    au = torch.stack([h[[min(L - 1, max(0, i * 2 + j)) for j in range(-4, 6)]].reshape(50, 384) for i in range(N)])
    V = np.load(points)[:, :2]
    P = np.stack([V[[70, 63, 105, 66, 107, 46, 53, 52, 65, 55]].mean(0), V[[300, 293, 334, 296, 336, 276, 283, 282, 295, 285]].mean(0), V[[4, 5, 129, 358]].mean(0)])
    M, o = mat(P); np.save(od + "/m.npy", np.c_[M, o])
    im = Image.open(photo).convert("RGB")
    F = im.transform((256, 256), Image.AFFINE, (M[0, 0], M[0, 1], o[0], M[1, 0], M[1, 1], o[1]), Image.BICUBIC); F.save(od + "/src.png")
    p = torch.from_numpy(np.asarray(F).copy()).permute(2, 0, 1)[None].float() / 127.5 - 1
    ref = enc(p); mi = enc(p * mk); m = torch.nn.functional.interpolate(mk[None], size=(32, 32))[:, :, None].expand(1, 1, 16, 32, 32)
    K = torch.cat([m, mi, ref], 1).expand(2, -1, -1, -1, -1)
    for g in range((N + 15) // 16):
        if ONLY is not None and g != ONLY: continue
        ix = range(g * 16, g * 16 + 16); t0 = time.time()
        if all(os.path.exists(f"{od}/{i:03d}.png") for i in ix if i < N): continue
        A = au[[min(N - 1, i) for i in ix]]; A2 = torch.cat([torch.zeros_like(A), A]).to(BF)
        z = z0.expand(1, 4, 16, 32, 32).clone(); sc.set_timesteps(ST)
        for t in sc.timesteps:
            q = u(torch.cat([torch.cat([z, z]), K], 1).to(BF), t, encoder_hidden_states=A2).sample.float()
            q0, q1 = q.chunk(2); z = sc.step(q0 + GS * (q1 - q0), t, z).prev_sample
        y = torch.cat([vae.decode((z[0].permute(1, 0, 2, 3)[i:i + 4] / .18215).to(BF)).sample.float() for i in range(0, 16, 4)])
        y = ((y / 2 + .5).clamp(0, 1) * 255).byte().permute(0, 2, 3, 1).numpy()
        for j, i in enumerate(ix):
            if i < N: Image.fromarray(y[j]).save(f"{od}/{i:03d}.png")
        print(f"묶음 {g + 1}/{(N + 15) // 16}, {round(time.time() - t0)}초", flush=True)
    print(f"끝: {N}장 → {od}")


if __name__ == "__main__":
    main()
