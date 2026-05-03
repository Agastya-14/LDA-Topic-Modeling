import json
from gensim import corpora, models
import pyLDAvis.gensim_models

# Load dictionary, corpus, model
dictionary = corpora.Dictionary.load("data/al_baqarah.dict")
corpus = corpora.MmCorpus("data/al_baqarah.mm")
lda_model = models.LdaModel.load("data/lda_model.pkl")

# Buat visualisasi
vis = pyLDAvis.gensim_models.prepare(lda_model, corpus, dictionary)
pyLDAvis.save_html(vis, "templates/lda_vis.html")

print("Visualisasi disimpan di templates/lda_vis.html")
