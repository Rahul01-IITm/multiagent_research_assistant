from tools.arxiv_search import search_arxiv
from agents.topic_refiner import refine_topic

def main():
    topic = input("Enter research topic: ")

    #step1: Refine topic
    refined = refine_topic(topic)
    print("\nRefined Topic:")
    print(refined)

    #step2: Search using refined topic
    papers = search_arxiv(topic)

    print("\nTop Papers Found:\n")

    for idx, paper in enumerate(papers, start=1):

        print(f"paper {idx}")
        print(f"Title: {paper['title']}")
        print(f"Authors: {', '.join(paper['authors'])}")
        print(f"Summary: {paper['summary'][:300]}")
        print(f"URL: {paper['url']}")
        print("-"*80)

    

    

if __name__ == "__main__":
    main()
