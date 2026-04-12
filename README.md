# cisc839-assignment-2

[![GitHub](https://img.shields.io/badge/GitHub-cisc839--assignment--1-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/elsayedelmandoh/cisc839-assignment-1)
[![X](https://img.shields.io/badge/X-1DA1F2?style=for-the-badge&logo=x&logoColor=white)](https://x.com/aangpy)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/elsayed-elmandoh-b5849a1b8/)

## table of contents

- [overview](#overview)
- [key features](#key-features)
- [setup](#setup)
- [usage](#usage)
- [deliverables](#deliverables)
- [references](#references)
- [contributing](#contributing)
- [author](#author)

## overview


## key features



## setup

### 0. prerequisites

- [git](https://git-scm.com/)
- [anaconda](https://www.anaconda.com/) or miniconda
- python 3.12

### 1. clone the repository

```bash
git clone https://github.com/elsayedelmandoh/cisc839-assignment-2
cd cisc839-assignment-2
```

### 2. create conda environment

```bash
conda create -n dataqueens python=3.12 -y
conda activate dataqueens
conda install pip -y
pip install -r requirements.txt
```

### 3. environment variables

create a `.env` file at the project root (see `.env.example` for required keys):

```bash
HF_TOKEN=your_huggingface_token_here
```

a huggingface token is required to download the aidev-pop dataset in `00-quickstart.ipynb`.

## usage

run the notebooks in order:

```bash
jupyter notebook
```

| notebook | task |
|----------|------|


## deliverables

```
docs/02-deliverables/
  A2_Report_elmandoua_elsayed.pdf          -- 4-page report (font 11)
  A2_Replication_Elmandoua_elsayed.zip     -- replication package (notebooks + excel log)
  AI_Prompt_Log_Elmandoua_elsayed.xlsx     -- ai prompt log (purpose, prompt, how used)
```

## references

full references are in [`docs/00-assignment2/01-references.md`](docs/00-assignment2/01-references.md).

| # | reference |
|---|-----------|


## contributing

contributions are welcome. to contribute:

1. fork the repository.
2. create a branch (`git checkout -b docs/my-change`).
3. commit with clear messages (`git commit -m 'add some docs'`).
4. push to your fork (`git push origin docs/my-change`).
5. open a pull request.

## author

elsayed elmandoh - nlp engineer

* connect on linkedin and x via [linktree](https://linktr.ee/elsayedelmandoh)
