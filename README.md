# attest-trial-contributor

The contributor's side of [attest-trial](https://github.com/punnerud/attest-trial): a repository that has its
own code validated in its own GitHub Actions run, by a workflow that it does not control.

- `validate.yml` calls the pinned workflow of attest-trial. The attestation is stored with this repository,
  and its certificate names attest-trial's workflow and commit as the signer.
- `forged.yml` writes a result by itself and attests it, to show that the checker refuses it.
