"""Target library for neglected disease drug discovery."""

from dataclasses import dataclass, field


@dataclass
class Target:
    """Represents a protein target for drug discovery."""

    target_id: str
    name: str
    disease: str
    organism: str
    uniprot_id: str
    binding_site_residues: list[str] = field(default_factory=list)


class TargetLibrary:
    """Library of top 10 neglected disease targets (WHO NTD list)."""

    NEGLECTED_DISEASE_TARGETS: list[Target] = [
        Target(
            target_id="trypanosoma_rel1",
            name="RNA editing ligase 1",
            disease="African sleeping sickness",
            organism="Trypanosoma brucei",
            uniprot_id="Q9XVB9",
            binding_site_residues=["K87", "R111", "D93", "G45"],
        ),
        Target(
            target_id="leishmania_ptri",
            name="Pteridine reductase 1",
            disease="Leishmaniasis",
            organism="Leishmania major",
            uniprot_id="P93460",
            binding_site_residues=["ASP161", "PHE113", "LEU188"],
        ),
        Target(
            target_id="plasmodium_dhfr",
            name="Dihydrofolate reductase",
            disease="Malaria",
            organism="Plasmodium falciparum",
            uniprot_id="P13917",
            binding_site_residues=["D54", "I14", "L46", "F58"],
        ),
        Target(
            target_id="mtb_inha",
            name="Enoyl-ACP reductase (InhA)",
            disease="Tuberculosis",
            organism="Mycobacterium tuberculosis",
            uniprot_id="P9WGR1",
            binding_site_residues=["I194", "I202", "F149", "M161"],
        ),
        Target(
            target_id="dengue_ns5",
            name="RNA-dependent RNA polymerase NS5",
            disease="Dengue fever",
            organism="Dengue virus",
            uniprot_id="P29990",
            binding_site_residues=["K29", "R213", "D533", "G600"],
        ),
        Target(
            target_id="chagas_cruzain",
            name="Cruzain (cysteine protease)",
            disease="Chagas disease",
            organism="Trypanosoma cruzi",
            uniprot_id="P25779",
            binding_site_residues=["C25", "H162", "N182", "W184"],
        ),
        Target(
            target_id="schistosoma_ts",
            name="Thymidylate synthase",
            disease="Schistosomiasis",
            organism="Schistosoma mansoni",
            uniprot_id="Q9GR13",
            binding_site_residues=["D169", "R176", "P303", "N226"],
        ),
        Target(
            target_id="filaria_gs",
            name="Glutamate synthase",
            disease="Lymphatic filariasis",
            organism="Brugia malayi",
            uniprot_id="A8PFM1",
            binding_site_residues=["K318", "E402", "H492"],
        ),
        Target(
            target_id="onchocerca_gst",
            name="Glutathione S-transferase",
            disease="Onchocerciasis",
            organism="Onchocerca volvulus",
            uniprot_id="P46435",
            binding_site_residues=["Y9", "R13", "D101", "K44"],
        ),
        Target(
            target_id="treponema_tp0751",
            name="Adhesin TP0751",
            disease="Yaws",
            organism="Treponema pallidum",
            uniprot_id="O83664",
            binding_site_residues=["H67", "E172", "D212"],
        ),
    ]

    @classmethod
    def get_all(cls) -> list[Target]:
        """Return all targets in the library."""
        return cls.NEGLECTED_DISEASE_TARGETS

    @classmethod
    def get_by_disease(cls, disease: str) -> list[Target]:
        """Return targets filtered by disease name (case-insensitive substring match)."""
        disease_lower = disease.lower()
        return [t for t in cls.NEGLECTED_DISEASE_TARGETS if disease_lower in t.disease.lower()]
