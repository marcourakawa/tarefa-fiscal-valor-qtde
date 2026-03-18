import pandas as pd
import plotly.express as px


def load_data(path: str) -> pd.DataFrame:
    """Carrega e limpa os dados"""
    df = pd.read_csv(path, sep=';', encoding='latin1')

    # padronizar colunas
    df.columns = df.columns.str.strip().str.lower()

    # limpar coluna valor (remove espaço, troca vírgula por ponto)
    df['valor'] = (
        df['valor']
        .astype(str)
        .str.strip()
        .str.replace(' ', '')              # remove espaços
        .str.replace(r'[^0-9,.-]', '', regex=True)  # remove lixo
        .str.replace('.', '', regex=False) # remove milhar
        .str.replace(',', '.', regex=False) # decimal
        .str.replace('--', '-', regex=False) # corrige duplo negativo
    )

    df['valor'] = pd.to_numeric(df['valor'], errors='coerce')

    # converter datas
    df['dataabertura'] = pd.to_datetime(df['dataabertura'], dayfirst=True)
    df['dataresposta'] = pd.to_datetime(df['dataresposta'], dayfirst=True)

    return df


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """Agrupa os dados"""
    return df.groupby(['fiscal', 'loja'], as_index=False).agg(
        qtde_tarefa=('id', 'count'),
        valor_total=('valor', 'sum')
    )


def plot_data(df_grouped: pd.DataFrame):
    """Gera gráficos"""

    fig1 = px.bar(
        df_grouped,
        x='loja',
        y='qtde_tarefa',
        color='fiscal',
        title='Quantidade de tarefas por fiscal e loja'
    )

    fig2 = px.bar(
        df_grouped,
        x='loja',
        y='valor_total',
        color='fiscal',
        title='Valor Total por fiscal e loja'
    )

    fig1.show()
    fig2.show()


def main():
    df = load_data('tarefa_fiscal (1).csv')
    df_grouped = transform_data(df)
    plot_data(df_grouped)


if __name__ == "__main__":
    main()