from langchain_community.document_loaders import CSVLoader

loader = CSVLoader('social_media_impact_1000_2016_2025.csv')

docs = loader.load()
print(docs[0])
