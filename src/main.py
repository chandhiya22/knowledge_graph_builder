from ingestion.document_loader import load_document
from nlp.preprocessing import preprocess_text
import os

def main():
    file_path = "sample_doc/sample.pdf"  # change if needed

    print("=" * 60)
    print("KNOWLEDGE GRAPH BUILDER - DAY 1 OUTPUT")
    print("=" * 60)

    # 1. Load document
    print(f"\n Loading document: {os.path.basename(file_path)}")
    raw_text = load_document(file_path)

    # 2. Print raw text preview
    print("\n Extracted Raw Text (First 500 characters):")
    print("-" * 60)
    print(raw_text[:500])

    # 3. Preprocess text
    print("\n Preprocessing text...")
    sentences = preprocess_text(raw_text)

    # 4. Print preprocessing results
    print(f"\n Total Sentences Extracted: {len(sentences)}")

    print("\n Sample Preprocessed Sentences:")
    print("-" * 60)
    for idx, sent in enumerate(sentences[:10], start=1):
        print(f"{idx}. {sent}")

    print("\n🎯 Day 1 Pipeline Completed Successfully")
    print("=" * 60)

if __name__ == "__main__":
    main()
