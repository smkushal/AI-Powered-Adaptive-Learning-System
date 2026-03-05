# test_data.py
from app.data.data_loader import data_loader

def test_data_loading():
    print("🧪 TESTING DATA LOADING...")
    
    # Test all data loaders
    math_data = data_loader.load_math_data()
    print(f"✅ Math: {len(math_data)} questions")
    if math_data:
        print(f"   Sample: ID={math_data[0]['id']}, Q={math_data[0]['question'][:50]}...")
    
    spelling_words = data_loader.load_spelling_words()
    print(f"✅ Spelling Words: {len(spelling_words)} words")
    if spelling_words:
        print(f"   Sample: {spelling_words[0]['word']}")
    
    spelling_quiz = data_loader.load_spelling_quiz()
    print(f"✅ Spelling Quiz: {len(spelling_quiz)} items")
    if spelling_quiz:
        print(f"   Sample: {spelling_quiz[0]['question']}")
    
    sentences = data_loader.load_reading_sentences()
    print(f"✅ Sentences: {len(sentences)} sentences")
    if sentences:
        print(f"   Sample: {sentences[0]['sentence'][:50]}...")
    
    paragraphs = data_loader.load_reading_paragraphs()
    print(f"✅ Paragraphs: {len(paragraphs)} paragraphs")
    if paragraphs:
        print(f"   Sample: {paragraphs[0]['paragraph'][:50]}...")
    
    print("\n🎉 DATA LOADING TEST COMPLETED!")

if __name__ == "__main__":
    test_data_loading()
