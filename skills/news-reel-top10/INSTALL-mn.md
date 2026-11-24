# News Reel ТОП 10: өөр компьютер дээр суулгах

1. Zip-ээ задлаад `news-reel-top10` хавтсыг `~/.claude/skills/` дотор тавина (zip нь **Downloads**-д байгаа бол):
   ```bash
   mkdir -p ~/.claude/skills && unzip ~/Downloads/news-reel-top10.zip -d ~/.claude/skills/
   ```
2. Програмууд (Mac, Homebrew-тэй бол):
   ```bash
   brew install node ffmpeg uv
   ```
   ```bash
   xcode-select --install
   ```
3. Claude Code-оо нээгээд: **"/news-reel-top10 template-ийг суулгаад smoke test хий"** гэж бичнэ (`/news-reel-top10`
   нь skill-ийг шууд ачаална). Claude template-ийг `~/Documents/news-reel` руу хуулж, `npm install` хийж,
   `secret`-ийг суулгаж, туршилтын render хийнэ (10-аад минут).
4. ElevenLabs key-ээ **өөрийн terminal** дээр хадгална (chat-д хэзээ ч бүү бич). Анхны компьютер дээрх key-ээ ашиглана:
   ```bash
   ~/.local/bin/secret set elevenlabs_api_key
   ```
5. Дараа нь жишээ нь: **"/news-reel-top10 өнөөдрийн монгол мэдээний топ 10 reel хий"** эсвэл
   **"/news-reel-top10 гадаад мэдээний reel хий"**.

Claude хоёр газар зогсож асууна: скриптээ батлах үед, ElevenLabs credit зарцуулахын өмнө.

Zip-д зураг, бичлэг, хөгжим, render ороогүй (лиценз, хэмжээний учир). Шинэ дугаар бүрт зургийг шинээр олно.
Хөгжим хэрэгтэй бол лицензтэй трэкээ `public/audio/music.mp3` болгож тавина.
