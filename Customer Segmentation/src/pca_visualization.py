from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

def visualize_pca(data, labels):

    pca = PCA(n_components=2)
    reduced = pca.fit_transform(data)

    plt.figure(figsize=(8,6))

    scatter = plt.scatter(
        reduced[:,0],
        reduced[:,1],
        c=labels,
        cmap='viridis',
        s=100
    )

    plt.colorbar(scatter)
    plt.title("Customer Segmentation using PCA")
    plt.xlabel("Principal Component 1")
    plt.ylabel("Principal Component 2")

    plt.savefig("outputs/pca_clusters.png")
    plt.show()