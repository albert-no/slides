# Lecture 14 figure sources (package P2)

Both figures are cropped from the publisher's image, not redrawn. The figure title band is removed. Each slide
supplies its own body-size key beside the image, because the source labels fall below the deck's label floor at slide size.

Crop method: a local HTML page places the source PNG with a negative offset and a uniform scale; headless Chromium
screenshots the window (no PIL or ImageMagick in the build environment).

```
chromium --headless=new --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
  --allow-file-access-from-files --window-size=W,H --screenshot=OUT.png file:///.../crop.html
```

## p2-vend1-architecture.png

- Source: Anthropic, "Project Vend: Can Claude run a small shop? (And why does that matter?)", 27 Jun 2025,
  https://www.anthropic.com/research/project-vend-1 , figure "Basic Architecture of Project Vend".
- Image URL: https://assets.claude.com/8565f8d42b64173f35ac33c14e4e6c6e7bb7693b.png (fetched 2026-12-27, HTTP 200)
- Source PNG: 4096×2304, sha256 77d4e142c79c9056ce48f7119ef5cf26a330fcd5235a21905de8b882376c254a
- Crop: source x 40–4056, y 310–2260 (title band above y 310 removed), scaled ×0.4.
- Crop page: `<img style="position:absolute;left:-16px;top:-124px;width:1638.4px;height:921.6px">`,
  window 1606×780.
- Output: 1606×780, sha256 568901fc6a82a18471398b5a38b61e2804b068c62fffa8b12d6e14e72a80bf56

## p2-vend2-networth.png

- Source: Anthropic, "Project Vend: Phase two", 18 Dec 2025, https://www.anthropic.com/research/project-vend-2 ,
  figure "Net worth over time".
- Image URL: https://assets.claude.com/6a40fb63a2e17a97b0a100e8e3bcdcd5433b2ec6.png (fetched 2026-12-27, HTTP 200)
- Source PNG: 3840×2160, sha256 7ec7f7b68cf3dd5d88b12f781605952bf50ce5aaa3039e5b30a0498d797925d3
- Crop: source x 50–3790, y 330–2110 (title band above y 330 removed), scaled ×0.42.
- Crop page: `<img style="position:absolute;left:-21px;top:-138.6px;width:1612.8px;height:907.2px">`,
  window 1571×748.
- Output: 1571×748, sha256 bc883a0d133c567e0d03a770f7f769e86c9c7ac78587f2f55a055aab8adacd92
