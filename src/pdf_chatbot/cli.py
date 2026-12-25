"""Command-line interface: python -m pdf_chatbot.cli document.pdf"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pdf_chatbot.core import PdfChatbot
from pdf_chatbot.pdf_loader import extract_text


def main() -> None:
    parser = argparse.ArgumentParser(description="Chat with a PDF document.")
    parser.add_argument("pdf", help="Path to the PDF file")
    args = parser.parse_args()

    chatbot = PdfChatbot(extract_text(args.pdf))
    print(f"Loaded {len(chatbot.chunks)} sections. Ask a question (or 'exit').")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit"}:
            break
        answers = chatbot.ask(question)
        if not answers:
            print("Bot: I could not find that in the document.")
            continue
        for answer in answers:
            print(f"\nBot ({answer.score:.0%} match): {answer.passage}")


if __name__ == "__main__":
    main()
