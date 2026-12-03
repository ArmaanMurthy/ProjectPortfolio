#!/bin/bash
# Converts the selected source media into web-ready files in assets/media/.
# Usage: bash scripts/build-media.sh   (run from the repo root)
# Manifest format: kind|source|destination|poster time|trim start|trim end|crf|mute
#   (the last five are optional and only used for videos; mute=1 drops the audio)
#   img  -> JPEG, long edge 1600px, quality 80
#   vid  -> H.264 MP4, long edge <=1280px, CRF 26, audio kept (AAC 96k), plus a poster JPEG
set -u
SRC="Source/Armaan Project materials"
OUT="assets/media"

while IFS='|' read -r kind src dest t ss to crf mute; do
  [ -z "$kind" ] && continue
  in="$SRC/$src"
  out="$OUT/$dest"
  mkdir -p "$(dirname "$out")"
  if [ ! -f "$in" ]; then echo "MISSING: $in"; continue; fi
  if [ "$kind" = "img" ]; then
    sips -s format jpeg -s formatOptions 80 -Z 1600 "$in" --out "$out" >/dev/null 2>&1 && echo "img  $dest"
  else
    if [ ! -f "$out" ]; then
      trim=""
      [ -n "${ss:-}" ] && trim="$trim -ss $ss"
      [ -n "${to:-}" ] && trim="$trim -to $to"
      audio="-c:a aac -b:a 96k -ac 2"
      [ "${mute:-}" = "1" ] && audio="-an"
      ffmpeg -nostdin -v error -y $trim -i "$in" \
        -vf "scale='if(gt(iw,ih),min(1280,iw),-2)':'if(gt(iw,ih),-2,min(1280,ih))',format=yuv420p" \
        -c:v libx264 -preset slow -crf ${crf:-26} -profile:v high $audio \
        -movflags +faststart "$out"
    fi
    ffmpeg -nostdin -v error -y -ss "${t:-1}" -i "$out" -frames:v 1 -q:v 3 "${out%.mp4}.jpg"
    echo "vid  $dest  $(du -h "$out" | cut -f1)"
  fi
done <<'EOF'
img|OCCA- Occupancy Controlled Cooling Automation(June 2026-November 2026)/OCCA Photos and Videos/newv2usethis.jpeg|occa/device-v2.jpg
img|OCCA- Occupancy Controlled Cooling Automation(June 2026-November 2026)/OCCA Photos and Videos/use this v2 CADWhatsApp Image 2026-11-25 at 07.48.39.jpeg|occa/cad-v2.jpg
img|OCCA- Occupancy Controlled Cooling Automation(June 2026-November 2026)/OCCA Photos and Videos/use this v1 imageWhatsApp Image 2026-11-25 at 07.46.49.jpeg|occa/device-v1.jpg
img|OCCA- Occupancy Controlled Cooling Automation(June 2026-November 2026)/OCCA Photos and Videos/use this OCCA_corrected_1.png|occa/detect-two.jpg
img|OCCA- Occupancy Controlled Cooling Automation(June 2026-November 2026)/OCCA Photos and Videos/Use this OCCA_corrected_3.png|occa/detect-three.jpg
img|OCCA- Occupancy Controlled Cooling Automation(June 2026-November 2026)/IRIS 2026/Use this Armaan with Medal.jpeg|occa/iris-medal.jpg
img|OCCA- Occupancy Controlled Cooling Automation(June 2026-November 2026)/IRIS 2026/Use this IRIS Booth2.jpeg|occa/iris-booth.jpg
img|OCCA- Occupancy Controlled Cooling Automation(June 2026-November 2026)/IRIS 2026/Use this Silver Medalists.jpeg|occa/iris-medalists.jpg
vid|OCCA- Occupancy Controlled Cooling Automation(June 2026-November 2026)/OCCA Photos and Videos/hero Use thisOCCA_IRIS_National_Fair_Demo.mp4|occa/demo.mp4|9
img|Helping Hand(June 2025-June 2026)/Helping Hand Website/Use this Image of me with arm.jpeg|helping-hand/with-arm.jpg
img|Helping Hand(June 2025-June 2026)/Helping Hand Website/Use this Image of assembled components.jpeg|helping-hand/components.jpg
img|Helping Hand(June 2025-June 2026)/Helping Hand Website/Use this image of back.jpeg|helping-hand/back.jpg
vid|Helping Hand(June 2025-June 2026)/Helping Hand Website/hero7s Voice Control Demo Sped Up.mp4|helping-hand/voice-demo.mp4|1
vid|Helping Hand(June 2025-June 2026)/Helping Hand Website/Use this Manual demo cork.MOV|helping-hand/cork-demo.mp4|8
vid|Helping Hand(June 2025-June 2026)/Helping Hand Website/Use this Manual Demo picking up a ball.mov|helping-hand/ball-demo.mp4|20
img|Mech Suit(July 2025-Present)/Mech Suit WEbsite/Must Use this recent prototype(2).jpeg|mech-suit/prototype.jpg
img|Mech Suit(July 2025-Present)/Use this(1).jpeg|mech-suit/early-build.jpg
img|Mech Suit(July 2025-Present)/Mech Suit WEbsite/Use this Drawing Left View.jpeg|mech-suit/drawing-left.jpg
img|Mech Suit(July 2025-Present)/Mech Suit WEbsite/Use this Drawing Right View.jpeg|mech-suit/drawing-right.jpg
img|Mech Suit(July 2025-Present)/Mech Suit WEbsite/Use this Drawing front view.jpeg|mech-suit/drawing-front.jpg
vid|Mech Suit(July 2025-Present)/Mech Suit WEbsite/hero Use this Armaan in Mech Suit moving.mov|mech-suit/moving.mp4|4|0|10||1
img|Mech Suit(July 2025-Present)/Mech Suit WEbsite/new image.jpeg|mech-suit/in-suit.jpg
vid|Mech Suit(July 2025-Present)/Mech Suit WEbsite/new video of saw arm(cut the last 10 seconds).mov|mech-suit/saw.mp4|6|26.5|43.75
vid|Mech Suit(July 2025-Present)/Mech Suit WEbsite/maybe use this Extreme begining explanation of plan of structure.mov|mech-suit/plan.mp4|6
img|Lightning Spear(May 2026-July 2026)/Spear Website/use this over the wood one WhatsApp Image 2026-12-02 at 20.52.15.jpeg|lightning-spear/spear.jpg
vid|Lightning Spear(May 2026-July 2026)/Spear Website/Hero Use this Demo WhatsApp Video 2026-11-26 at 19.46.47.mp4|lightning-spear/demo.mp4|14
vid|Lightning Spear(May 2026-July 2026)/Spear Website/Use this explanationIMG_5104.MOV|lightning-spear/explanation.mp4|8
vid|Cannon (June 2024-November 2024)/Cannon Website/Hero Use this Demo V2Success.mov|cannon/demo.mp4|3|10|17
vid|Cannon (June 2024-November 2024)/Cannon Website/use thisSuccessV22.mov|cannon/close-up.mp4|1
vid|OCCA- Occupancy Controlled Cooling Automation(June 2026-November 2026)/OCCA Photos and Videos/Use this OCCA IRIS Video.mov|occa/iris-presentation.mp4|2|||28
vid|Helping Hand(June 2025-June 2026)/Helping Hand Website/Use this Helping Hand V2 IRIS Video.mov|helping-hand/iris-presentation.mp4|2|||28
vid|Helping Hand(June 2025-June 2026)/Helping Hand Website/must use this Version 1 Voice control explanation table mounted.mov|helping-hand/v1-explanation.mp4|40|||28
vid|Cannon (June 2024-November 2024)/Cannon Website/Use this Description of Work.mov|cannon/description.mp4|20|||28
EOF

# Apply any EXIF rotation to the pixels, so the stored size matches what browsers show.
python3 - <<'PY'
import glob
from PIL import Image, ImageOps
for f in glob.glob("assets/media/*/*.jpg"):
    im = Image.open(f)
    if im.getexif().get(0x0112, 1) != 1:
        ImageOps.exif_transpose(im).save(f, quality=82)
PY
