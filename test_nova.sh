#!/data/data/com.termux/files/usr/bin/bash

echo "[Nova]: Hello, I'm ready."

handle_user_input() {
  case "$1" in
    save\ note:*)
      note="${1#save note: }"
      echo "$(date +%T) NOTE: $note" >> ~/nova/memory.txt
      echo "[Nova]: Note saved."
      ;;

    search\ notes:*)
      query="${1#search notes: }"
      echo "[Nova]: Searching notes for '$query'..."
      grep -i "$query" ~/nova/memory.txt || echo "[Nova]: No matches found."
      ;;

    read\ memory)
      echo "[Nova]: Memory for today:"
      cat ~/nova/memory.txt
      ;;

    clear\ memory)
      > ~/nova/memory.txt
      echo "[Nova]: Today's memory cleared."
      ;;

    organize\ files)
      echo "[Nova]: Starting file organizer..."

      TARGET_DIR="$HOME/storage/downloads"
      cd "$TARGET_DIR" || { echo "[Nova]: Cannot access $TARGET_DIR"; return; }

      mkdir -p Music Images Documents Archives Videos Others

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
      ;;

    exit)
      echo "[Nova]: Goodbye!"
      exit 0
      ;;

    *)
      echo "[Nova]: Sorry, I didn't understand that."
      ;;
  esac
}

while true; do
  read -p "> " user_input
  handle_user_input "$user_input"
done
