import spacy
from spacy.training.example import Example
from training_data import TRAIN_DATA

nlp = spacy.blank("id")

ner = nlp.add_pipe("ner")
for _, annotations in TRAIN_DATA:
    for ent in annotations.get("entities"):
        ner.add_label(ent[2])

optimizer = nlp.begin_training()

for i in range(20):  # jumlah epoch
    for text, annotations in TRAIN_DATA:
        example = Example.from_dict(nlp.make_doc(text), annotations)
        nlp.update([example], sgd=optimizer)

nlp.to_disk("model_resume_ner")
print("Model trained and saved to model_resume_ner")