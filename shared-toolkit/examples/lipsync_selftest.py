#!/usr/bin/env python3
"""모델을 받기 전에, 설치한 패키지와 코드가 CPU에서 끝까지 도는지 가짜 무게로 시험한다 (몇 분, 인터넷 불필요).

사용: <가상환경>/bin/python lipsync_selftest.py <LatentSync 코드 폴더> [시험 자리, 기본 ./selftest]
  성공하면 마지막에 '자체 시험 통과'와 결과 영상 길이가 나온다. 얼굴은 무작위 무늬로 나오는 게 정상(진짜 모델이 아니라서).
"""
import os, subprocess, sys, types
import numpy as np


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    R = os.path.abspath(sys.argv[1]); W = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else "selftest")
    P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"); os.makedirs(W, exist_ok=True); os.chdir(W)
    import torch, soundfile as sf
    from PIL import Image, ImageDraw
    from diffusers import AutoencoderKL
    from transformers import WhisperConfig, WhisperModel, WhisperFeatureExtractor
    sys.path.insert(0, R)
    k = types.ModuleType("latentsync.utils.util"); k.zero_rank_log = lambda *a, **b: None
    import latentsync, latentsync.utils  # noqa: F401
    sys.modules["latentsync.utils.util"] = k
    from latentsync.models.unet import UNet3DConditionModel
    from omegaconf import OmegaConf
    u = UNet3DConditionModel(**OmegaConf.to_container(OmegaConf.load(R + "/configs/unet/stage2.yaml").model))
    torch.save({a: b for a, b in u.state_dict().items() if a.startswith(("conv_in.", "conv_out."))}, "fake_unet.pt"); del u
    AutoencoderKL(down_block_types=["DownEncoderBlock2D"] * 4, up_block_types=["UpDecoderBlock2D"] * 4,
                  block_out_channels=[128, 256, 512, 512], layers_per_block=2, latent_channels=4, sample_size=256).save_pretrained("fake_vae")
    c = WhisperConfig(d_model=384, encoder_layers=4, decoder_layers=4, encoder_attention_heads=6, decoder_attention_heads=6,
                      encoder_ffn_dim=1536, decoder_ffn_dim=1536, num_mel_bins=80)
    WhisperModel(c).save_pretrained("fake_whisper"); WhisperFeatureExtractor(feature_size=80).save_pretrained("fake_whisper")
    im = Image.new("RGB", (720, 1280), (200, 180, 160)); ImageDraw.Draw(im).ellipse((240, 300, 480, 620), fill=(230, 200, 180)); im.save("photo.png")
    V = np.zeros((478, 3)); V[:, :2] = (360, 460)
    for i in [70, 63, 105, 66, 107, 46, 53, 52, 65, 55]: V[i, :2] = (310, 420)
    for i in [300, 293, 334, 296, 336, 276, 283, 282, 295, 285]: V[i, :2] = (410, 420)
    for i in [4, 5, 129, 358]: V[i, :2] = (360, 480)
    np.save("photo.npy", V)
    t = np.arange(int(0.6 * 24000)) / 24000; sf.write("line.wav", (0.2 * np.sin(2 * np.pi * 220 * t)).astype("float32"), 24000)
    py = sys.executable
    subprocess.run([py, P + "/lipsync_photo.py", "--ls-src", R, "--unet", "fake_unet.pt", "--vae", "fake_vae", "--whisper", "fake_whisper",
                    "photo.png", "photo.npy", "line.wav", "mouth", "--steps", "2"], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([py, P + "/lipsync_paste.py", "photo.png", "mouth", R, "line.wav", "out.mp4"], check=True)
    subprocess.run([py, os.path.join(os.path.dirname(os.path.abspath(__file__)), "lipsync_check.py"), "photo.png", "out.mp4", "mouth"], check=True)
    print("자체 시험 통과:", os.path.join(W, "out.mp4"))


if __name__ == "__main__":
    main()
