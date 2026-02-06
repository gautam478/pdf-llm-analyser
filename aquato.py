import fitz
import re
# import json
import ollama


def run(pdf_path):
    
    complete_text = ""
    doc = fitz.open(pdf_path)
    for page in doc:
        complete_text += page.get_text()
    doc.close()

    def data_extract(pattern):
        return re.findall(pattern, complete_text)
    

    names = data_extract(r"Name:\s*([A-Za-z ]+)")

    emails = data_extract(r"[a-zA-Z0-9]+(?:\.[a-zA-Z0-9]+)*@gmail\.com")

    ratings = data_extract(r"\b[1-5]/5\b")

    review_pattern = r"Rating:\s*[1-5]/5\s*(.*?)(?=Name:|$)"
    reviews = re.findall(review_pattern, complete_text, flags = re.S)
    reviews = [r.strip() for r in reviews]

    raw_data = list(zip(names, emails, ratings, reviews))

    final_data=[]

    for name, email, rating, review in raw_data:
        final_data.append({
            "name": name,
            "email": email,
            "rating": rating,
            "review": " ".join(review.split())
        })

    # print(final_data)

    # with open("aquato_reviews.json", "w", encoding="utf-8") as f:
    #     json.dump(final_data, f, indent=2, ensure_ascii=False)


    # with open("aquato_reviews.json", "r", encoding="utf-8") as f:
    #     final_data = json.load(f)


    text_for_ai = ""
    for d in final_data:
        text_for_ai += f"Rating: {d['rating']}\nReview: {d['review']}\n\n"

    # print(text_for_ai)

    prompt = f"""
    Analyze the following app reviews and give:
    1. Overall rating
    2. Summary
    3. Common complaints
    4. Praised features
    5. Improvement suggestions

    {text_for_ai}
    """

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]


# print(run("aquato-reviews.pdf"))