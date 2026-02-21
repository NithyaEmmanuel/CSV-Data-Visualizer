import marimo

__generated_with = "0.18.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import matplotlib.pyplot as plt
    from io import BytesIO
    return BytesIO, mo, pd, plt


@app.cell
def _(mo):
    file_upload = mo.ui.file(filetypes=[".csv"])
    file_upload
    return (file_upload,)


@app.cell
def _(BytesIO, file_upload, mo, pd):
    if file_upload.value:
        content = file_upload.contents() 
        if isinstance(content, (tuple, list)) and len(content) >= 3:
            csv_bytes = content[2]
        elif isinstance(content, (bytes, bytearray)):
            csv_bytes = content
        else:
            csv_bytes = None
   
        df = pd.read_csv(BytesIO(csv_bytes)) if csv_bytes else None
    else:
        df = None

    mo.ui.table(df) if df is not None else mo.md("📁 Upload CSV")

    return (df,)


@app.cell
def _(df, mo):
    x = None
    y = None
    chart_type = None
    data_limit = None

    if df is not None:
        cols = list(df.columns)
        x = mo.ui.dropdown(cols, value=cols[0], label="X")
        y = mo.ui.dropdown(cols, value=cols[1], label="Y")
        chart_type = mo.ui.dropdown(["scatter", "line", "bar", "area", "hist"], value="scatter", label="Type")
    
        if len(df) > 10:
            data_limit = mo.ui.slider(start=10, stop=len(df), value=len(df), step=10, label="Data Rows")
        else:
            data_limit = mo.ui.slider(start=1, stop=len(df), value=len(df), step=1, label="Data Rows")

    mo.hstack([x, y, chart_type, data_limit]) if df is not None else mo.md("Waiting for data...")

    return chart_type, data_limit, x, y


@app.cell
def _(chart_type, data_limit, df, mo, plt, x, y):
    result = None
    if df is not None and x is not None:
        df_chart = df.to_native() if hasattr(df, 'to_native') else df
    
        x_val = x.value
        y_val = y.value
        chart_val = chart_type.value
        limit_val = data_limit.value
    
        df_limited = df_chart.head(limit_val)
    
        fig, ax = plt.subplots(figsize=(8, 5))
    
        ax.grid(True, alpha=0.3)
    
        if chart_val == "scatter":
            ax.scatter(df_limited[x_val], df_limited[y_val], alpha=0.6)
        elif chart_val == "line":
            ax.plot(df_limited[x_val], df_limited[y_val], marker='o')
        elif chart_val == "bar":
            ax.bar(df_limited[x_val], df_limited[y_val], alpha=0.7)
        elif chart_val == "area":
            ax.fill_between(range(len(df_limited)), df_limited[y_val], alpha=0.6)
            ax.plot(df_limited[y_val], linewidth=2)
        else:
            ax.hist(df_limited[y_val], bins=20, alpha=0.7, edgecolor='black')
        ax.set_xlabel(x_val)
        ax.set_ylabel(y_val)
        ax.set_title(f"{chart_val.title()} Chart")
        plt.tight_layout()
    
        result = fig
    else:
        result = mo.md(f"Debug: df={df is not None}, x={x is not None}")

    result

    return


if __name__ == "__main__":
    app.run()
