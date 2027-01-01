import os
from gwflow import Workflow
from gwflow_hmftools_peach import peach

inputs = dict(normal="N", germline_vcf="T.purple.germline.vcf.gz", haplotypes="haplotypes.38.tsv",
            functions="haplotype_functions.38.tsv", drugs="peach_drugs.38.tsv")
gwf = Workflow()
task = peach(**inputs, resources=dict(cores=4, memory="16g", walltime="12:00:00"),
                 image=os.environ.get("WORKFLOW_SIF"))
analysis = gwf.task(task, key="pair")
