"""Independent replication of Group 10's core historical forecasts.

Run from any directory: python src/verify_forecasts.py
Uses NumPy OLS, the supplied aligned source workbook and reference CSV tables.
Does not overwrite the supplied tables.
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'BankOfCanada_Complete_Data_With_CPI.xlsx'
TABLES = ROOT / 'results' / 'tables'
b = pd.read_excel(DATA, sheet_name='MonthlyData').sort_values('date').reset_index(drop=True)
b['date'] = pd.to_datetime(b['date'])
cols = ['V122667758','V122667761','V122667759','V122667762',
        'V122667763','V122667812','V122667814','CPI_YoY']
assert len(b) == 121 and b['date'].is_unique and b[cols].notna().all().all()
assert (b['date'].dt.to_period('M') == pd.period_range('2016-07','2026-07',freq='M')).all()
assert (b.V122667758 > 0).all()
for name, series in [('Card','V122667761'),('Personal','V122667759'),('Unsecured','V122667763')]:
    b[name] = 100 * b[series] / b.V122667758
b['Spread'] = b.V122667812 - b.V122667814
b['LagCPI'] = b.CPI_YoY.shift(1)
b['Change3'] = b.Card.diff(3)
b['Actual'] = b.Card.shift(-3)
b['Delta'] = b.Actual - b.Card
b['TargetIndex'] = b.index + 3
D = b.dropna(subset=['Change3','Actual','LagCPI'])
predictors = ['Card','Change3','Personal','Unsecured']

def predict(train, row, features, response):
    X = np.column_stack([np.ones(len(train)), train[features].to_numpy()])
    coef = np.linalg.lstsq(X, train[response].to_numpy(), rcond=None)[0]
    v = np.r_[1., row[features].to_numpy(dtype=float)]
    return float(v @ coef)

rows = []
for i,row in D.iterrows():
    train = D[D.TargetIndex <= i]
    if len(train) < 60:
        continue
    s = row.Card
    result = dict(Origin=row.date, Target=b.loc[i+3,'date'], Actual=row.Actual,
                  TrainingExamples=len(train), M1=s)
    result['M2'] = s + predict(train,row,['Spread'],'Delta')
    result['M3'] = predict(train,row,predictors,'Actual')
    result['M4'] = predict(train,row,predictors+['Spread'],'Actual')
    result['M1_CPI'] = s + predict(train,row,['LagCPI'],'Delta')
    result['M2_CPI'] = s + predict(train,row,['Spread','LagCPI'],'Delta')
    result['M3_CPI'] = predict(train,row,predictors+['LagCPI'],'Actual')
    result['M4_CPI'] = predict(train,row,predictors+['Spread','LagCPI'],'Actual')
    rows.append(result)
f = pd.DataFrame(rows)
assert len(f)==53
ref = pd.read_csv(TABLES/'30_cpi_all_models_forecasts.csv',parse_dates=['Origin','Target'])
models = ['M1','M2','M3','M4','M1_CPI','M2_CPI','M3_CPI','M4_CPI']
assert f[['Origin','Target','TrainingExamples']].equals(ref[['Origin','Target','TrainingExamples']])
np.testing.assert_allclose(f[['Actual']+models],ref[['Actual']+models],rtol=0,atol=1e-9)
score = []
for m in models:
    err=f[m]-f.Actual
    score.append(dict(model=m, MAE=err.abs().mean(), RMSE=np.sqrt((err**2).mean()), bias=err.mean()))
score=pd.DataFrame(score)
print(f'Verified {len(f)} common forecast targets: {f.Target.min():%Y-%m} to {f.Target.max():%Y-%m}')
print(score.to_string(index=False,float_format=lambda x:f'{x:.6f}'))
print('Maximum absolute prediction difference vs. supplied forecasts:', (f[models]-ref[models]).abs().max().max())
