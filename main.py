from check_steup import checkSetup
from parser import *
from pipeline import crawl
from researcher import *

def main():
    prompt = input("Describe your business proposal:\n> ").strip()
    brief = parse_prompt(prompt)

    print("\nStructured brief:")
    print(brief.model_dump_json(indent=2))

    evidence = crawl(
        brief,
        results_per_question=3,
        max_pages=5,
    )

    print("\nCollected evidence:")
    print(
        EvidenceBatch(items=evidence).model_dump_json(indent=2)
    )

if __name__ == "__main__":
    checkSetup()
    main()

