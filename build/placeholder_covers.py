import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
for name, col in (("cover_front", "#1F4E9C"), ("cover_back", "#F4F2EC")):
    fig = plt.figure(figsize=(6, 9))
    fig.patch.set_facecolor(col)
    fig.savefig("figures/%s.pdf" % name)
    plt.close(fig)
print("placeholders written")
