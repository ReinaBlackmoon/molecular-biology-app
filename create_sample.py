import scanpy as sc

print("Downloading dataset...")

adata = sc.datasets.pbmc3k()

print("Saving dataset to file...")

adata.write("pbmc3k.h5ad")

print("Done! File saved as pbmc3k.h5ad")
