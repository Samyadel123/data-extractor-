# Data Extractor

A python package to help in Extracting phase in our project 

## Instructions 

1. data_logger is used to export metadata about the downloaded 
    pdfs(Summary ,Title,Authors,Published,PDF Link)

2. labe_maker is used to put label on downloaded PDFs so for Example 
    we downloaded PDFs on quantum we make a directory in data folder 
    called quantum and save filed to as file1 , file2 ,.... and so on 

3. downloader is used to download the pdf to a file 

4. arixv_query is used for quring metadata and file link 

----

## TODO:

- [ ] use google drive to log the files 


- [ ] use luige or airflow to make the process automated 

- [ ] use DVC to keep track of data versioning 


## to get setup

1. download uv
 
```bash
pip install uv
```

2. run 
```bash
uv sync
```

3. to run any script 

```bash
uv run some_script.py
```

4. to add a depency 

```bash 
uv add some_lib
```

