from gensim import corpora, models
import json

with open("data/al_baqarah.json", "r", encoding="utf-8") as f:
    docs = [d["text"] for d in json.load(f)]

dictionary = corpora.Dictionary([doc.split() for doc in docs])
dictionary.save("data/al_baqarah.dict")

corpus = [dictionary.doc2bow(doc.split()) for doc in docs]
corpora.MmCorpus.serialize("data/al_baqarah.mm", corpus)

lda_model = models.LdaModel(
    corpus=corpus,
    id2word=dictionary,
    num_topics=5,
    random_state=42,
    passes=10,
    alpha="auto"
)
lda_model.save("data/lda_model.pkl")
