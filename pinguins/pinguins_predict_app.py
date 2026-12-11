import pickle

from flask import Flask, jsonify, request

from pinguins_predict_service import predict_single

app = Flask('pinguins-predict')

models = {}
for nom in ['lr', 'svm', 'tree', 'knn']:
    with open(f'models/pinguins-{nom}.pck', 'rb') as f:
        models[nom] = pickle.load(f)


def predict(nom):
    penguin = request.get_json()
    dv, sc, model = models[nom]
    species_id, species = predict_single(penguin, dv, sc, model)

    result = {
        'model': nom,
        'species_id': int(species_id),
        'species': species,
    }

    return jsonify(result)


@app.route('/predict/lr', methods=['POST'])
def predict_lr():
    return predict('lr')


@app.route('/predict/svm', methods=['POST'])
def predict_svm():
    return predict('svm')


@app.route('/predict/tree', methods=['POST'])
def predict_tree():
    return predict('tree')


@app.route('/predict/knn', methods=['POST'])
def predict_knn():
    return predict('knn')


if __name__ == '__main__':
    app.run(debug=True, port=8000)
