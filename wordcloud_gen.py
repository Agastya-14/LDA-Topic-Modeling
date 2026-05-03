from gensim import corpora, models
from wordcloud import WordCloud

dictionary = corpora.Dictionary.load("data/al_baqarah.dict")
corpus = corpora.MmCorpus("data/al_baqarah.mm")
lda_model = models.LdaModel.load("data/lda_model.pkl")

for i in range(lda_model.num_topics):
    words = dict(lda_model.show_topic(i, topn=30))
    wc = WordCloud(width=400, height=200, background_color="white").generate_from_frequencies(words)
    wc.to_file(f"static/topic_{i+1}.png")

print("Wordcloud per topik disimpan di folder static/")
