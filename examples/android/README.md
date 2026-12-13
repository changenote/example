# Android Gradle version properties

Use the [sample properties](fixture/gradle.properties) to try Android versioning without a complete Android build.
The property names are a supported project convention, not mandatory Android
names. A real app's Gradle build must map them to Android's `versionName`
and `versionCode`.

## Inspect the plan

Use a local CLI build with Android Gradle properties support.
The older CI CLI pin does not include this format.

With sibling `changenote` and `example` checkouts, run from the `example` root:

```sh
cargo build --locked --manifest-path ../changenote/Cargo.toml -p changenote
cli="$(cd ../changenote && pwd)/target/debug/changenote"
work=$(mktemp -d)
cp -R examples/android/fixture/. "$work/"
"$cli" --root "$work" status
```

Compare the result with [expected-status.json](expected-status.json).

## Verify release writes

```sh
uv run --no-project python scripts/verify_android.py \
  --cli ../changenote/target/debug/changenote
```

This separate verifier needs Python 3.11 or later and a compatible CLI,
but no Java, Gradle, or Android SDK.
Compare the [expected properties](expected-gradle.properties) with the sample.
Only the disposable copy receives release writes.

## Limits

- Check Google Play's code limit and previously published codes separately from Android's signed 32-bit limit.
- Verify build overrides and actual APK metadata separately.
- CLI generation and replay must use a compatible version.

See the [Android release guide](https://github.com/changenote/changenote/blob/main/docs/android.md)
for supported separators, code limits, build overrides, and rollout details.
