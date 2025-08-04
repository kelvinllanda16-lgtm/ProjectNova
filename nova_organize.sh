#!/data/data/com.termux/files/usr/bin/bash

echo "[Nova]: Starting file organizer..."

TARGET_DIR="$HOME/storage/downloads"
cd "$TARGET_DIR" || { echo "[Nova]: Cannot access $TARGET_DIR"; exit 1; }

mkdir -p Music Images Documents Archives Videos Others

# Loop through files and move based on extension
for file in *; do
  if [ -f "$file" ]; then
    case "$file" in
      *.mp3|*.wav) mv "$file" Music/ ;;
      *.jpg|*.jpeg|*.png|*.gif) mv "$file" Images/ ;;
      *.pdf|*.doc|*.docx|*.txt) mv "$file" Documents/ ;;
      *.zip|*.rar|*.tar.gz) mv "$file" Archives/ ;;
      *.mp4|*.mkv|*.webm) mv "$file" Videos/ ;;
      *) mv "$file" Others/ ;;
    esac
    echo "[Nova]: Moved $file"
  fi
done

echo "[Nova]: Organizing done!"
