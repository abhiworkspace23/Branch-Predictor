def predict(model, sample):
    return int(model.predict([sample])[0])