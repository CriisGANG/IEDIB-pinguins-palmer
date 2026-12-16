# IEDIB-pinguins-palmer

Classificador de l'espècie dels pingüins de l'arxipèlag de Palmer (Adelie, Chinstrap o Gentoo) amb quatre models de scikit-learn: regressió logística, SVM, arbre de decisió i KNN. Els models es serveixen amb Flask. És la tasca 3.1 del mòdul Programació d'intel·ligència artificial (IEDIB, curs 2026-27).

## Estructura

- `notebooks/pinguins.ipynb`: preparació de les dades (dataset `penguins` de Seaborn), entrenament dels quatre models, serialització i una anàlisi per comentar les peticions (mitjanes de cada espècie, l'error del KNN amb els seus veïns i l'arbre de decisió).
- `models/`: els quatre models serialitzats amb Pickle (`pinguins-lr.pck`, `pinguins-svm.pck`, `pinguins-tree.pck` i `pinguins-knn.pck`). Cada fitxer guarda el `DictVectorizer`, el `StandardScaler` i el model.
- `pinguins/pinguins_predict_service.py`: prepara les dades d'un pingüí nou i fa la predicció.
- `pinguins/pinguins_predict_app.py`: servidor Flask amb un servei per a cada model (`/predict/lr`, `/predict/svm`, `/predict/tree` i `/predict/knn`) al port 8000.
- `notebooks/client.ipynb`: client que envia dues peticions a cada model amb `curl`.
- `environment.yml`: entorn de Conda exportat.
- `.vscode/settings.json`: configuració de VS Code perquè gestioni els entorns amb Conda.

## Execució

Crear i activar l'entorn:

```
conda env create
conda activate pinguins-palmer
```

1. Executar `notebooks/pinguins.ipynb` amb el kernel de l'entorn per entrenar i desar els models.
2. Des de l'arrel del projecte, posar en marxa el servidor: `python pinguins/pinguins_predict_app.py`.
3. Executar `notebooks/client.ipynb`.

Encert amb el conjunt de prova (67 pingüins): 100 % la regressió logística, la SVM i l'arbre de decisió, i 98,5 % el KNN, que n'erra un.
