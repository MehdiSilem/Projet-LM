"""Prétraitement sklearn de lignes RH, appris uniquement par fit."""
from collections import Counter
from numbers import Real
import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.utils.validation import check_is_fitted
from cadre_modelisation import NUMERIC, CATEGORICAL


def missing(value):
    return value is None or (isinstance(value, Real) and np.isnan(value))


class RHPreprocessor(TransformerMixin, BaseEstimator):
    """Sélection explicite, imputation, one-hot et échelle selon le modèle.

    X est une séquence de dictionnaires. Les autres clés sont ignorées.
    Les diagnostics ne modifient jamais l’état ajusté.
    """
    def __init__(self, model='logistic', with_hours=False):
        self.model = model
        self.with_hours = with_hours

    def _raw(self, X):
        rows = list(X)
        if not rows:
            raise ValueError('Population vide')
        for row in rows:
            if any(field not in row for field in self.fields_):
                raise ValueError('Champ candidat absent')
        numeric = np.array([[np.nan if missing(r[f]) else float(r[f]) for f in self.numeric_] for r in rows])
        if np.isinf(numeric).any():
            raise ValueError('Mesure infinie')
        categorical = [[r[f] for f in CATEGORICAL] for r in rows]
        for row in categorical:
            for v in row:
                if not missing(v) and not isinstance(v, (str,Real)):
                    raise ValueError('Type catégoriel invalide')
                if isinstance(v, Real) and np.isinf(v):
                    raise ValueError('Catégorie infinie')
        return numeric, categorical

    @staticmethod
    def _token(value):
        # Codes numériques 1 et 1.0 ont la même sémantique.
        return f'{float(value):g}' if isinstance(value,Real) else value

    def _impute(self, numeric, categorical):
        numeric = np.where(np.isnan(numeric), self.medians_, numeric)
        categorical = np.array([[self._token(self.modes_[j] if missing(v) else v)
                                 for j,v in enumerate(row)] for row in categorical], dtype=object)
        return numeric, categorical

    def fit(self, X, y=None):
        if self.model not in ('logistic','forest') or not isinstance(self.with_hours,bool):
            raise ValueError('Modèle ou variante invalide')
        self.numeric_ = list(NUMERIC)+(['AmplitudeMoyenneHeures'] if self.with_hours else [])
        self.fields_ = self.numeric_+list(CATEGORICAL)
        numeric, categorical = self._raw(X)
        self.empty_fields_ = []
        self.medians_ = []
        for j,field in enumerate(self.numeric_):
            values = numeric[:,j][~np.isnan(numeric[:,j])]
            self.medians_.append(float(np.median(values)) if len(values) else 0.0)
            if not len(values): self.empty_fields_.append(field)
        self.medians_ = np.array(self.medians_)
        self.modes_ = []
        for j,field in enumerate(CATEGORICAL):
            values = [row[j] for row in categorical if not missing(row[j])]
            if values:
                if len({isinstance(v,str) for v in values})!=1:
                    raise ValueError('Types mélangés dans '+field)
                counts = Counter(values)
                self.modes_.append(min(v for v,n in counts.items() if n==max(counts.values())))
            else:
                self.modes_.append('MANQUANT')
                self.empty_fields_.append(field)
        numeric,categorical = self._impute(numeric,categorical)
        # Ordre sémantique conservé, vocabulaire limité aux modalités apprises.
        categories=[]
        for j,field in enumerate(CATEGORICAL):
            values=set(categorical[:,j])
            if field=='BusinessTravel':
                order=['Non-Travel','Travel_Rarely','Travel_Frequently']
                categories.append([v for v in order if v in values]+sorted(values-set(order)))
            else:
                categories.append(sorted(values))
        self.encoder_ = OneHotEncoder(categories=categories,handle_unknown='ignore',sparse_output=False,dtype=np.float64)
        self.encoder_.fit(categorical)
        self.scaler_ = StandardScaler().fit(numeric) if self.model=='logistic' else None
        self.feature_names_ = list(self.numeric_)+list(self.encoder_.get_feature_names_out(CATEGORICAL))
        self.feature_sources_ = list(self.numeric_)+[f for f,cats in zip(CATEGORICAL,self.encoder_.categories_) for _ in cats]
        self.training_rows_ = len(numeric)
        return self

    def transform(self, X):
        check_is_fitted(self,'encoder_')
        numeric,categorical = self._impute(*self._raw(X))
        if self.scaler_ is not None: numeric=self.scaler_.transform(numeric)
        result=np.column_stack([numeric,self.encoder_.transform(categorical)])
        if not np.isfinite(result).all(): raise ValueError('Sortie non finie')
        return result

    def diagnostics(self, X):
        check_is_fitted(self,'encoder_')
        _,categorical=self._impute(*self._raw(X))
        return {'empty_training_fields':list(self.empty_fields_),
                'unknown_counts':{f:int(sum(v not in cats for v in categorical[:,j]))
                                  for j,(f,cats) in enumerate(zip(CATEGORICAL,self.encoder_.categories_))}}

    def get_feature_names_out(self, input_features=None):
        check_is_fitted(self,'encoder_')
        return np.array(self.feature_names_,dtype=object)


def make_preprocessing_pipeline(model='logistic', with_hours=False):
    from sklearn.pipeline import Pipeline
    return Pipeline([('preprocess',RHPreprocessor(model=model,with_hours=with_hours))])
