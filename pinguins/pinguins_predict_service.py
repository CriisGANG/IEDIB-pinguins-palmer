import pandas as pd

categorical = ['island', 'sex']
numerical = ['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g']
especies = ['Adelie', 'Chinstrap', 'Gentoo']


def predict_single(penguin, dv, sc, model):
    # Mateixa preparació que a l'entrenament: escalat de les numèriques i one-hot de les categòriques
    df = pd.DataFrame([penguin])
    df[numerical] = sc.transform(df[numerical])
    x = dv.transform(df[categorical + numerical].to_dict(orient='records'))
    y_pred = model.predict(x)
    return (y_pred[0], especies[y_pred[0]])
