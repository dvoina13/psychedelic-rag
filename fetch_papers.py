from Bio import Entrez
import json

Entrez.email = "your@email.com"  # required by PubMed

def fetch_abstracts(query, max_results=50):
    # Search PubMed
    handle = Entrez.esearch(db="pubmed", term=query, retmax=max_results)
    record = Entrez.read(handle)
    ids = record["IdList"]
    print(f"Found {len(ids)} papers")

    # Fetch abstracts
    handle = Entrez.efetch(db="pubmed", id=ids, rettype="abstract", retmode="xml")
    records = Entrez.read(handle)

    papers = []
    for article in records["PubmedArticle"]:
        try:
            title = str(article["MedlineCitation"]["Article"]["ArticleTitle"])
            abstract = str(article["MedlineCitation"]["Article"]["Abstract"]["AbstractText"][0])
            year = str(article["MedlineCitation"]["Article"]["Journal"]["JournalIssue"]["PubDate"].get("Year", "unknown"))
            pmid = str(article["MedlineCitation"]["PMID"])
            papers.append({"pmid": pmid, "title": title, "abstract": abstract, "year": year})
        except KeyError:
            continue  # skip papers with missing fields

    return papers

papers = fetch_abstracts("psilocybin OR DMT OR ketamine AND consciousness", max_results=50)
print(f"Successfully fetched {len(papers)} abstracts")

with open("papers.json", "w") as f:
    json.dump(papers, f, indent=2)

print("Saved to papers.json")
