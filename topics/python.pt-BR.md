---
topic: Python
links:
  - {title: "Documentação do Python", url: "https://docs.python.org/pt-br/3/"}
---
Python é uma linguagem de programação de uso geral, interpretada e de tipagem dinâmica, conhecida pela sintaxe legível, por uma biblioteca padrão muito ampla e por um enorme ecossistema de pacotes. É a linguagem dominante em engenharia de dados, analytics e machine learning, além de uma escolha comum para serviços de backend, automação e scripts. Seu alcance vem menos da velocidade bruta e mais de bibliotecas como pandas, NumPy e PySpark e dos muitos SDKs que fornecedores de nuvem e de dados publicam primeiro para ela.

Em trabalhos de backend e de dados, Python costuma ser a cola entre sistemas: código de orquestração no Airflow ou no Dagster, transformações com pandas ou Polars, APIs com FastAPI ou Django e testes com pytest. Quem trabalha com a linguagem precisa conhecer seus trade-offs: o interpretador de referência, o CPython, depende há muito tempo de um global interpreter lock que limita o uso de threads em tarefas intensivas de CPU, por isso a computação pesada vai para extensões nativas, multiprocessamento ou engines como o Spark. Type hints opcionais, verificados por ferramentas como o mypy, e ambientes isolados gerenciados com venv ou uv mantêm bases de código maiores sustentáveis.
