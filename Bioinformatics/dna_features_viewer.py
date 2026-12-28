from pathlib import Path
from dan_features_viewer import BiopythonTranslator
from mpl_toolkits.axes_grid1.anchored_artists import AnchoredSizeBar
from matplotpib.font_manager import FontProperties

################################################################
gb_path = Path("{.gb FILE PATH}")
dna_type = "{DNA TOPOLOGY}" # circular or linear

highlighted = {"{HIGHLIGHTED GENE NAME}":
    {"fill": "{HIGHLIGHTED GENE FILL COLOR}", # e.g., #212c3e
    "border": "{HIGHLIGHTED GENE BORDER COLOR}", # e.g., #212c3e
    "label": "{HIGHLIGHTED GENE LABEL COLOR}" # e.g., #212c3e
    }
}

fig_width = 4 # inch (8: one page width)

scale_bp = 500 # base pair (500 = 500 bp, 1_000 = 1 kb)
scale_label = "{SCALE BAR LABEL}"
scale_y_ax = 0.4 # y location of scale bar (0 = bottom, 1 = top)
################################################################

record = BiopythonTranslator().translate_record(str(gb_path), record_class=dna_type, filetype="genbank", )
record.labels_spacing = 1

for feature in record.features:
    feature.color = "white"
    feature.thickness = 10
    feature.linewidth = 0.5
    feature.linecolor = "#212c3e"
    feature.fontdict.update({"fontsize": 6, "color": "#212c3e", })
    feature.box_color = None
    feature.box_linewidth = 0

    if feature.label in highlighted:
        style = highlighted[feature.label]
        feature.color = style["fill"]
        feature.linecolor = style["border"]
        feature.fontdict["color"] = style["label"]

ax, _ = record.plot(figure_width=fig_width, with_ruler=False, annotate_inline=True, strand_in_label_threshold=7, max_label_length=40, )
ax.lines[0].set_linewidth(1)
ax.set_ylim(-0.5, 0.5) # the vertical plot range of image

scale_bar = AnchoredSizeBar(
    ax.transData,
    size=scale_bp,
    label=scale_label,
    loc="upper right",
    bbox_to_anchor=(1.0, scale_y_ax),
    bbox_transform=ax.transAxes,
    borderpad=0,
    pad=0.25,
    sep=3,
    frameon=False,
    size_vertical=0, # the vertical thickness of the scale bar
    color="black",
    fontpropoerties=FontProperties(size=5),
)
ax.add_artist(scale_bar)

ax.figure.savefig(gb_path.with_name(gb_path.stem + ".svg"), bbox_inches="tight", )
