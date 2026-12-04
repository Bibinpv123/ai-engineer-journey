# week07/embeddings.py  — today's experiment script
import numpy as np
from sentence_transformers import SentenceTransformer
from week07.embed import embed_ollama

SENTENCES = [
    # food (0-9)
    "Biryani is my favourite lunch.", "Appam tastes great with stew.",
    "My grandmother makes the best fish curry.", "Dosa with coconut chutney is a perfect breakfast.",
    "This restaurant serves spicy chicken fry.", "Payasam is the sweet dish at every Onam sadya.",
    "I had puttu and kadala curry this morning.", "Fresh parotta with beef roast is hard to beat.",
    "Banana chips make a crunchy snack.", "We ordered pizza for dinner tonight.",
    # cricket (10-19)
    "Virat Kohli scored a century yesterday.", "The bowler took five wickets in the final over.",
    "India beat Australia by six runs.", "Sanju Samson hit three sixes in a row.",
    "The umpire gave him out leg before wicket.", "Rain stopped play during the test at Lord's.",
    "The captain decided to bat first after the toss.", "A spinner bowled a maiden over.",
    "The IPL auction set a new record price.", "He was caught at slip for a duck.",
    # cloud computing (20-29)
    "We deployed the app on AWS.", "Kubernetes restarts containers when they crash.",
    "The database runs on a managed cloud instance.", "Auto-scaling adds machines when traffic spikes.",
    "Our files are stored in an S3 bucket.", "Azure and Google Cloud offer free credits.",
    "The virtual machine has 8 CPUs and 32 GB of RAM.", "A load balancer spreads requests across instances.",
    "Lambda functions run only when triggered.", "We pay for cloud compute by the hour.",
    # Kerala travel (30-39)
    "The houseboat drifted through the Alleppey backwaters.", "Tea gardens cover the hills of Idukki.",
    "Fort Kochi has Chinese fishing nets on the shore.", "Varkala beach sits below red cliffs.",
    "We saw elephants at the Thekkady wildlife sanctuary.", "Athirappilly waterfall roars in the monsoon.",
    "Wayanad is cool and misty in December.", "Kovalam has a lighthouse beside the sea.",
    "Bekal Fort looks over the Arabian Sea.", "Eravikulam park is home to the Nilgiri tahr.",
    # banking (40-49)
    "I opened a savings account at SBI.", "The bank raised its fixed deposit rate to 7.5%.",
    "My home EMI is debited on the 5th of every month.", "UPI payments are instant and free.",
    "The credit card bill is due next week.", "Banks check your CIBIL score before lending.",
    "I transferred money to my brother through NEFT.", "The ATM charged a fee after five withdrawals.",
    "A cheque takes two days to clear.", "Car financing needs a down payment of 20%.",
]


bge = SentenceTransformer("BAAI/bge-small-en-v1.5")
A = embed_ollama(SENTENCES)
B = bge.encode(SENTENCES)
print(A.shape, B.shape)


def cosine(a: np.ndarray, b: np.ndarray) -> float:
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

print(cosine(A[0], A[1]))    # two food sentences  → high
print(cosine(A[0], A[15]))   # food vs cricket     → lower


def nearest(query: str, k: int = 3):
    q = embed_ollama([query])[0]
    scores = [cosine(q, v) for v in A]
    for i in np.argsort(scores)[::-1][:k]:
        print(f"  {scores[i]:.3f}  {SENTENCES[i]}")

for q in ["what should I eat", "server hosting", "places to visit near Munnar",
          "loan interest", "who won the match"]:
    print(q); nearest(q)


from sklearn.manifold import TSNE
import matplotlib.pyplot as plt

xy = TSNE(n_components=2, perplexity=10, random_state=0).fit_transform(A)
groups = ["food", "cricket", "cloud", "travel", "banking"]
for g in range(5):
    plt.scatter(xy[g*10:(g+1)*10, 0], xy[g*10:(g+1)*10, 1], label=groups[g])
plt.legend(); plt.title("nomic-embed-text"); plt.savefig("week07/embeddings.png")
print("saved week07/embeddings.png")

# run: uv run python -m week07.embeddings
