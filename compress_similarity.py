# compress_similarity.py
import pickle, gzip, os

IN = "similarity.pkl"        # existing big file (176 MB)
OUT = "similarity.pkl.gz"    # compressed output

# Load the object from the original pickle
with open(IN, "rb") as f_in:
    obj = pickle.load(f_in)

# Save it into a gzipped pickle
with gzip.open(OUT, "wb") as f_out:
    pickle.dump(obj, f_out, protocol=pickle.HIGHEST_PROTOCOL)

# Print sizes for sanity check
orig_mb = os.path.getsize(IN) / (1024 * 1024)
comp_mb = os.path.getsize(OUT) / (1024 * 1024)
print(f"Compressed {IN}: {orig_mb:.2f} MB  ->  {OUT}: {comp_mb:.2f} MB")
print("Done. You can now delete similarity.pkl from the repo and commit similarity.pkl.gz instead.")
