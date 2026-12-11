# dhcpSym spatiotemporal cortical surface atlas

Left-right symmetric templates of the cortical surface of the newborn brain, one for each week of
postmenstrual age from 28 to 44, built by Williams et al. (2023) from the third data release of the
developing Human Connectome Project (dHCP; Edwards et al., 2022). For each week and hemisphere: white,
pial, midthickness, very inflated and spherical surfaces on a 32,492-vertex mesh whose vertices
correspond between the hemispheres, maps of sulcal depth, thickness, T1w/T2w ratio and vertex area,
and, for all weeks but 40, a registration sphere to the week-40 template. The authors distribute them
on the page "Cortical Surface Template" of the Biomedical Image Analysis Group of Imperial College
London (https://brain-development.org/brain-atlases/atlases-from-the-dhcp-project/cortical-surface-template/),
which calls their space dhcpSym. They are a new construction, not a resampling of dhcpAsym, the
asymmetric atlas of Bozek et al. (2018): Williams et al. applied its method to a larger sample and
more weeks, then made the result symmetric. Each week is a cohort, with its own folder
(`cohort-<N>/`). TemplateFlow's third dHCP template, dhcpVol, is volumetric.

## Participants

The templates were built from "887 scan sessions from 783 neonates (578 healthy term-born; 683
singletons; 360 females)" of the third dHCP release, born at a median gestational age of 39.0 weeks
(range 23.0 to 43.6) and scanned at a median postmenstrual age of 40.9 weeks (range 26.7 to 45.1)
(Williams et al., 2023); the paper's selection criteria (scans at 37 weeks or later) apply to its
analyses, not to the templates. BioMedIA's GitHub repository of dHCP release notes gives their
demographic data
(https://github.com/BioMedIA/dHCP-release-notes/blob/master/supplementary_files/combined.tsv). No
source says how many of dhcpAsym's 270 infants are among them.

The neonates were scanned without sedation between 2015 and 2019 at the Evelina Newborn Imaging
Centre, Evelina London Children's Hospital, with the approval of the National Research Ethics
Committee and the written consent of their families, on a 3 T Philips Achieva with a 32-channel
neonatal coil. The T2w images (TR 12 s, TE 156 ms, 0.8 × 0.8 mm in plane, 1.6 mm slices overlapping
by 0.8 mm) were motion corrected and super-resolved to 0.5 mm isotropic. Williams et al. (2023) do not
describe the T1w images behind the T1w/T2w maps.

Each weekly template averages the neonates with adaptive-kernel weighting, as dhcpAsym does. No
source gives the number of neonates or the kernel width of any week, so `tpl-dhcpSym_cohorts.tsv`
gives the sample size as `n/a`.

| Cohorts | Age (weeks, postmenstrual) | Authors' files |
|---|---|---|
| `cohort-28` to `cohort-35` | 28 to 35, weeks that dhcpAsym does not cover | `week-28_*` to `week-35_*` |
| `cohort-36` to `cohort-44` | 36 to 44, weeks also in dhcpAsym (another construction) | `week-36_*` to `week-44_*` |

## Methods

Williams et al. (2023) aligned all neonates rigidly to fs_LR's 32k space (Van Essen et al., 2012),
averaged them per week, and refined the averages by registering each neonate to its closest weekly
template with MSM (Robinson et al., 2014, 2018) until they converged (the spheres' metadata name
iteration 7, of a run of December 2020), then removed the bias towards the adult reference with the
inverse of the average affine transformation and de-drifting, as Bozek et al. (2018) did. For each
week, MSM then registered the left and right sulcal depth maps to each other in both directions, as
Garcia et al. (2018) did; the average of the left-to-right deformation and the inverse of the
right-to-left one defined a symmetric space, to which all data of the week were resampled. The files'
GIFTI provenance shows the sulcal depth, thickness and T1w/T2w maps of both hemispheres, and the
left surfaces, resampled from that symmetric sphere onto the week's left sphere (the right surfaces
record only a flip of their normals), so a vertex index is the same point in both hemispheres: at
the same vertex, sulcal depth correlates between the hemispheres at 0.966 to 0.980 (0.66 to 0.71 in
dhcpAsym), and a week's left sphere and mirrored right sphere lie a median of 0.08 to 0.23 degrees
apart.

Williams et al. (2023) write that residual asymmetries "were removed by averaging the left and right
sulcal depth templates", but the maps of `dhcpSym_template.zip` are not averages: at the same vertex,
left and right differ by up to 2.7 to 7.2 mm. The 17 averaged maps, the registration targets of
their asymmetry analyses, are in the authors' GitHub repository
https://github.com/metrics-lab/CorticalAsymmetry, which states no license. Nor are the surfaces
mirror images: once centred, the left surfaces lie 2.6 to 3.6 mm (RMS) from the mirrored right ones.

For each neonate, thickness is the distance between corresponding white and pial vertices (the
template averages it); `area` gives each vertex a third of the area of its triangles on the pial
surface (Williams et al., 2023), and equals the vertex areas of the week's pial surface within
6.3e-7 mm². To reach the 40-week template, the authors registered each symmetric template to the
next and concatenated the registrations: the `space-dhcpSym40` spheres hold them (weeks 39 and 41
are single registrations). With Connectome Workbench, such a sphere replaces the week's sphere as the
source of a resampling onto the cohort-40 sphere.

The mesh has fs_LR's 32k triangles, and its spheres lie a median of 0.32 to 0.70 degrees (up to 1.30)
from fs_LR's, but it is not fs_LR space: Williams et al. (2023) map dhcpSym to fs_LR with a
template-to-template registration, whose sphere (week 40, left hemisphere) is in their repository
(`dHCP_HCP-YA/dHCP_HCP-YA.MSMStrain.sphere.reg.surf.gii`), not in TemplateFlow. Nor do these files
correspond to dhcpAsym's by vertex index: the spheres of the same week lie a median of 3.4 to 4.9
degrees (up to 11.7) apart. The scripts that align individual surfaces to the templates are at
https://github.com/ecr05/dHCP_template_alignment.

## Files

Each of the 338 files is an entry of the authors' `dhcpSym_template.zip` (last modified on
2021-10-19), byte for byte but for the change below. Chris Markiewicz added them to TemplateFlow in
February 2024 (templateflow/templateflow#163).

In December 2026, the AnatomicalStructurePrimary metadata of the 32 `space-dhcpSym40` spheres
became CortexLeft or CortexRight, after the hemisphere in their names (`scripts/set_structure.py`;
see `CHANGES`). The point sets of 28 of them said Invalid and those of weeks 39 and 41 had no
metadata, so Connectome Workbench read all 32 as surfaces of no structure, and the left sphere of
cohort 44 also said CortexRight in the file's metadata. The authors' files are the same. Nothing else
changed.

As in dhcpAsym, the white, pial, midthickness and very inflated surfaces of a week and hemisphere
each sit at a translation of their own, their centroids 4 to 733 mm from the origin. In cohort 28,
left, the centroids are (-140.9, -1.4, -17.4) mm for the white surface, (-8.6, -8.0, -1.6) for the
pial, (203.2, 56.8, 34.0) for the midthickness and (-49.8, -16.6, 6.1) for the very inflated. Their
shapes agree: once each is centred, the pial surface lies 0.77 to 1.02 mm (RMS) from the white, and
the midthickness equals (white + pial) / 2 within 0.01 mm. The authors' files are the same; no source
gives their intended position, and TemplateFlow does not move them: centre the surfaces of a week
before showing or combining them. All are in RAS orientation.

Thickness is 0 at up to 150 vertices per file, and the T1w/T2w ratio at up to 1,539; in cohort 40, all
these zeros lie on the medial wall of the authors' week-40 masks (below).

`dhcpSym_template.zip`, which the authors' page links, also holds 197 files that TemplateFlow does
not: the maps of every week but 40 resampled to the week-40 template (`space-dhcpSym40`: sulcal
depth, thickness, T1w/T2w ratio, area, and thickness and area corrected for folding, `corr_thickness`
and `corr_surface_area`), three more corrected maps of weeks 28 and 40, and medial wall masks of week
40 (3,726 vertices of medial wall, the same in both hemispheres). The provenance of the corrected
maps of week 40 records sulcal depth regressed out (`wb_command -metric-regression ... -remove
..._sulc.shape.gii`), while Williams et al. (2023) write that they regressed out "cortical
curvature".

TemplateFlow 2.0 renames no file. It records the cohorts' ages as postmenstrual weeks
(`template_description.json` gave months) and adds `tpl-dhcpSym_cohorts.tsv`.

| Files (in `cohort-<N>/`) | Content | Authors' file (`week-<N>_hemi-{left,right}_space-dhcpSym_dens-32k_*`) |
|---|---|---|
| `hemi-{L,R}_den-32k_{white,pial,midthickness}.surf.gii` | Anatomical surfaces (positions above) | `{wm,pial,midthickness}.surf.gii` |
| `hemi-{L,R}_den-32k_veryinflated.surf.gii` | Very inflated surface | `vinflated.surf.gii` |
| `hemi-{L,R}_den-32k_sphere.surf.gii` | The week's sphere, radius 100 mm | `sphere.surf.gii` |
| `hemi-{L,R}_den-32k_{sulc,thickness,myelinmap}.shape.gii` | Sulcal depth, thickness (mm), T1w/T2w ratio | `{sulc,thickness,myelinmap}.shape.gii` |
| `hemi-{L,R}_den-32k_area.shape.gii` | Vertex areas of the pial surface (mm²) | `surface_area.shape.gii` |
| `hemi-{L,R}_space-dhcpSym40_sphere.surf.gii` (all cohorts but 40) | Registration to the week-40 sphere (above) | `week-to-40-registrations/{left,right}.<N>-to-40/{left,right}.<N>-to-40sphere.reg.surf.gii` |

## License

CC BY 4.0 (`CC-BY-4.0`, in `LICENSE`), which TemplateFlow gave the template in February 2024
(templateflow/templateflow#163). It is TemplateFlow's choice: the authors state no license, neither
on their page nor in `dhcpSym_template.zip`.

## References

- Bozek J, Makropoulos A, Schuh A, Fitzgibbon S, Wright R, Glasser MF, Coalson TS, O'Muircheartaigh J,
  Hutter J, Price AN, Cordero-Grande L, Teixeira RPAG, Hughes E, Tusor N, Baruteau KP, Rutherford MA,
  Edwards AD, Hajnal JV, Smith SM, Rueckert D, Jenkinson M, Robinson EC (2018). Construction of a
  neonatal cortical surface atlas using Multimodal Surface Matching in the Developing Human Connectome
  Project. NeuroImage 179:11-29. https://doi.org/10.1016/j.neuroimage.2018.06.018
- Edwards AD, Rueckert D, Smith SM, et al. (2022). The Developing Human Connectome Project neonatal
  data release. Front Neurosci 16:886772. https://doi.org/10.3389/fnins.2022.886772
- Garcia KE, Robinson EC, Alexopoulos D, Dierker DL, Glasser MF, Coalson TS, Ortinau CM, Rueckert D,
  Taber LA, Van Essen DC, Rogers CE, Smyser CD, Bayly PV (2018). Dynamic patterns of cortical
  expansion during folding of the preterm human brain. Proc Natl Acad Sci USA 115(12):3156-3161.
  https://doi.org/10.1073/pnas.1715451115
- Robinson EC, Jbabdi S, Glasser MF, Andersson J, Burgess GC, Harms MP, Smith SM, Van Essen DC,
  Jenkinson M (2014). MSM: a new flexible framework for Multimodal Surface Matching. NeuroImage
  100:414-426. https://doi.org/10.1016/j.neuroimage.2014.05.069
- Robinson EC, Garcia K, Glasser MF, Chen Z, Coalson TS, Makropoulos A, et al. (2018). Multimodal
  surface matching with higher-order smoothness constraints. NeuroImage 167:453-465.
  https://doi.org/10.1016/j.neuroimage.2017.10.037
- Van Essen DC, Glasser MF, Dierker DL, Harwell J, Coalson T (2012). Parcellations and hemispheric
  asymmetries of human cerebral cortex analyzed on surface-based atlases. Cereb Cortex
  22(10):2241-2262. https://doi.org/10.1093/cercor/bhr291
- Williams LZJ, Fitzgibbon SP, Bozek J, Winkler AM, Dimitrova R, Poppe T, Schuh A, Makropoulos A,
  Cupitt J, O'Muircheartaigh J, Duff EP, Cordero-Grande L, Price AN, Hajnal JV, Rueckert D, Smith SM,
  Edwards AD, Robinson EC (2023). Structural and functional asymmetry of the neonatal cerebral cortex.
  Nat Hum Behav 7(6):942-955. https://doi.org/10.1038/s41562-023-01542-8
