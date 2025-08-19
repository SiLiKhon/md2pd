# md2pd

Simple python tool to extract tables from Markdown and convert them to `pandas.DataFrame` objects.

## Installation

```bash
pip install git+https://github.com/SiLiKhon/md2pd.git
```

## Usage

```python
import md2pd

# read file and get a list of dataframes:
tables = md2pd.extract_tables("filename.md")
```
