import arxiv
import pandas as pd

def fetch_papers(category, max_results=50):
    search = arxiv.Search(
        query=f"cat:{category}",
        max_results=max_results,
        sort_by=arxiv.SortCriterion.SubmittedDate
    )

    papers = []
    for result in search.results():
        papers.append({
            "title": result.title,
            "abstract": result.summary.replace("\n", " "),
            "categories": ", ".join(result.categories),
            "published": result.published.strftime("%Y-%m-%d"),
            "pdf_url": result.pdf_url
        })

    return papers


if __name__ == "__main__":
    all_papers = []

    categories = ["cs.AI", "cs.LG", "cs.CL"]

    for cat in categories:
        print(f"Fetching {cat} papers...")
        all_papers.extend(fetch_papers(cat, max_results=50))

    df = pd.DataFrame(all_papers)
    df.drop_duplicates(subset="title", inplace=True)

    df.to_csv("data/papers.csv", index=False)
    print(f"Saved {len(df)} papers to data/papers.csv")
