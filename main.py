import sys

from service.professor import conversar

if __name__ == "__main__":
    # Garante acentos e emojis no terminal do Windows, que nem sempre usa UTF-8.
    sys.stdout.reconfigure(encoding="utf-8")
    conversar()
