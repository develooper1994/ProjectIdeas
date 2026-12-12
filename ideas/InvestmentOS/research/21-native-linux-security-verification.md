# NP06 — native Linux security platform partial pass

Date: 2026-12-12. Actual isolated reference platform evidence, not security certification or application-level authorization.

[Run 48993472427](https://github.com/develooper1994/ProjectIdeas/actions/runs/48993472427), [job 150693115902](https://github.com/develooper1994/ProjectIdeas/actions/runs/48993472427/job/150693115902), SUCCESS. Workflow commit 8c42b3b5c3bf47bf472f77dc7effbb300aba18d9. Probe commit 1b876d44339c9189f3f95448eb781b90c7035b9a, script blob e76d6017f4c3e22986f0a770a753a9afb25ad56f. Ubuntu 24.04 disposable runner; unique temporary loop-backed LUKS2 volume and synthetic random key in tmpfs, no user account data or credential output.

```text
NP06_HOST_CREDENTIAL_AUTHENTICATION_PASS
NP06_PRIVATE_ADMISSION_NEGATIVE_PASS
NP06_LUKS2_PRIVATE_BACKUP_REOPEN_PASS
NP06_UDS_KERNEL_UID_PASS
NP06_UDS_WRONG_UID_REJECT_PASS
NP06_REFERENCE_ENV 7.0.0-1020-azure
cryptsetup 2.7.0 flags: UDEV BLKID KEYRING FIPS KERNEL_CAPI HW_OPAL 
systemd 255 (255.4-1ubuntu8.19)
NP06_OS_SQLITE 3.45.1
NP06_NATIVE_PLATFORM_PARTIAL_PASS
```

Actual host credential encrypt/decrypt, wrong credential name and tamper rejection; positive encrypted mount identity and negative unencrypted directory/missing key admission; SQLite WAL data and online backup written under encrypted mount, closed and reopened after rejecting wrong LUKS key; exact recovered content and integrity checks; raw backing bytes did not contain synthetic plaintext marker or SQLite header. Actual local kernel SO_PEERCRED UID checked and mismatched UID denied despite forged payload UID. Temporary disposable resources only. OS Python SQLite 3.45.1 is used for platform probe, not the production candidate rusqlite/SQLite 3.54.1. Reference admission function is not the real application authority or TOCTOU proof. No live key, private data or production service. No TPM requirement proven, no defense against unlocked administrator, no independent audit. Windows/macOS adapters still untested under [ADR-PLAT-001](../planning/17-rust-first-platform-portability.md). Native reference NP06 platform subchecks pass; integrated review and product tests remain. No gate promoted.
