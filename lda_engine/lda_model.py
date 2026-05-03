import json
from gensim import corpora, models

class LDAModel:
    def __init__(self, model_path="data/lda_model.pkl", dict_path="data/al_baqarah.dict", corpus_path="data/al_baqarah.mm", json_path="data/al_baqarah.json"):
        self.dictionary = corpora.Dictionary.load(dict_path)
        self.corpus = corpora.MmCorpus(corpus_path)
        self.lda_model = models.LdaModel.load(model_path)
        with open(json_path, "r", encoding="utf-8") as f:
            self.ayat = json.load(f)

    def get_topics(self, num_words=10):
        topics = []
        for idx in range(self.lda_model.num_topics):
            words = self.lda_model.show_topic(idx, topn=num_words)
            topics.append((idx+1, words))
        return topics

    def get_sample_ayat(self, topic_id, topn=3):
        doc_topics = [self.lda_model.get_document_topics(doc) for doc in self.corpus]
        ayat_relevan = []
        for i, doc in enumerate(doc_topics):
            for tid, prob in doc:
                if tid == topic_id-1 and prob > 0.2:
                    ayat_relevan.append(self.ayat[i]["text"])
        return ayat_relevan[:topn]
