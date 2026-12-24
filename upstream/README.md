# Independent checkout

The parent project uses Git SHA-256. The source uses Git SHA-1. Store the dependency as an ignored standalone repository with its own origin, pinned below. Keep the original sources and cached outputs unchanged.

For a fresh workspace with no existing checkout, run from the project root.

```sh
git init --object-format=sha1 upstream/codon-torus-syntax
git -C upstream/codon-torus-syntax remote add origin https://github.com/Dr-Logvinovich/codon-torus-syntax.git
git -C upstream/codon-torus-syntax fetch --depth=1 --no-tags origin 293afddb5a804978b8047803f861474545aae83d
git -C upstream/codon-torus-syntax checkout --detach FETCH_HEAD
git -C upstream/codon-torus-syntax rev-parse HEAD
git -C upstream/codon-torus-syntax status --porcelain
```

Expect the exact commit in the fetch command and an empty status. The pin depends on the remote retaining that object. Preserve the checkout for repeat access. Do not run the bundled master script in this directory. See [source inventory](../references/SOURCE_MANIFEST.md).
