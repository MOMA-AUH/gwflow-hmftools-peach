import shlex

from gwflow import Task, task_template

from .inputs import resolve_image, validate
from .parameters import validate_sample
from .resources import job_budget


@task_template
def peach(*, normal, germline_vcf, haplotypes, functions, drugs, resources, image=None) -> Task:
    """Run hmftools-peach:2.0.0--hdfd78af_1 using the released image or a local override."""
    options, heap = job_budget(resources)

    validate_sample(normal)
    staged = {"germline.vcf.gz": germline_vcf, "haplotypes.tsv": haplotypes,
              "functions.tsv": functions, "drugs.tsv": drugs}
    outputs = {key: f"{normal}.peach.{suffix}.tsv" for key, suffix in {
        "events": "events", "gene_events": "gene.events", "all": "haplotypes.all",
        "best": "haplotypes.best", "qc": "qc",
    }.items()}
    args = ["peach", f"-Xmx{heap}m", "-sample_name", normal, "-vcf_file", "germline.vcf.gz",
            "-haplotypes_file", "haplotypes.tsv", "-function_file", "functions.tsv",
            "-drugs_file", "drugs.tsv", "-output_dir", "./"]

    validate(staged)
    task = Task(inputs=list(staged.values()))
    target = task.target("process", inputs=task.inputs, stage_as=staged,
                         outputs=list(outputs.values()), image=resolve_image(image), **options)
    target << shlex.join(args)
    for key, filename in outputs.items():
        task.retain(key, source=target.output(filename), path=filename)
    return task
