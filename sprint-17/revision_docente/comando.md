cd $env:USERPROFILE\IFCD107
python -m venv .venv
Set-ExecutionPolicy -Scope Process Bypass
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt jupyter
python -m jupyter nbconvert --to notebook --execute --inplace sprint-16\04_evaluacion.ipynb
