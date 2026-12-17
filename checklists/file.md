# FILE — File handling, storage and content processing

Owner prompt: security. References: ASVS, WSTG (thematic).

**Domain evidence gate:** Only authorized and validated operations occur; unsafe file paths/content or excess work are rejected; retention holds.

### FILE-01
- **Control:** Verify file size, count, type and content checks, including server-side validation after upload.
- **Verify:** Trace upload, storage, processing, delivery and cleanup; inspect policies and bounded isolated file fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Only authorized and validated operations occur; unsafe file paths/content or excess work are rejected; retention holds.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-02
- **Control:** Ensure untrusted content uses isolated storage and safe filenames; no executable uploads.
- **Verify:** Trace upload, storage, processing, delivery and cleanup; inspect policies and bounded isolated file fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Only authorized and validated operations occur; unsafe file paths/content or excess work are rejected; retention holds.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-03
- **Control:** Review authorization of upload, download, preview, export, delete and sharing operations.
- **Verify:** Trace upload, storage, processing, delivery and cleanup; inspect policies and bounded isolated file fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Only authorized and validated operations occur; unsafe file paths/content or excess work are rejected; retention holds.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-04
- **Control:** Check object storage ACLs, bucket policy, signed URL scope/lifetime and cleanup.
- **Verify:** Trace upload, storage, processing, delivery and cleanup; inspect policies and bounded isolated file fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Only authorized and validated operations occur; unsafe file paths/content or excess work are rejected; retention holds.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-05
- **Control:** Verify archives, images, documents and media parsers use bounded memory/time and safe extraction.
- **Verify:** Trace upload, storage, processing, delivery and cleanup; inspect policies and bounded isolated file fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Only authorized and validated operations occur; unsafe file paths/content or excess work are rejected; retention holds.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-06
- **Control:** Review malware screening/content sanitization when required by product threat model.
- **Verify:** Trace upload, storage, processing, delivery and cleanup; inspect policies and bounded isolated file fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Only authorized and validated operations occur; unsafe file paths/content or excess work are rejected; retention holds.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-07
- **Control:** Check file-serving headers, MIME handling, caching and safe rendering in browser/mobile clients.
- **Verify:** Trace upload, storage, processing, delivery and cleanup; inspect policies and bounded isolated file fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Only authorized and validated operations occur; unsafe file paths/content or excess work are rejected; retention holds.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-08
- **Control:** Assess orphaned files, temporary files, stale signed links and failed upload cleanup.
- **Verify:** Trace upload, storage, processing, delivery and cleanup; inspect policies and bounded isolated file fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Only authorized and validated operations occur; unsafe file paths/content or excess work are rejected; retention holds.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-09
- **Control:** Review sensitive file encryption, metadata stripping, and deletion/retention guarantees.
- **Verify:** Trace upload, storage, processing, delivery and cleanup; inspect policies and bounded isolated file fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Only authorized and validated operations occur; unsafe file paths/content or excess work are rejected; retention holds.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-10
- **Control:** Verify quotas and handling of interrupted, duplicate or concurrent uploads.
- **Verify:** Trace upload, storage, processing, delivery and cleanup; inspect policies and bounded isolated file fixtures.
- **Acceptance:** All applicable conditions specified by this control are evidenced. Domain gate: Only authorized and validated operations occur; unsafe file paths/content or excess work are rejected; retention holds.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-11
- **Control:** Uploaded file metadata is treated as untrusted independently of file contents.
- **Verify:** Inspect filename/content-type/EXIF persistence and rendering.
- **Acceptance:** Uploaded file metadata is treated as untrusted independently of file contents.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-12
- **Control:** Temporary upload location is private and not served directly by the app.
- **Verify:** Review upload path and serving configuration.
- **Acceptance:** Temporary upload location is private and not served directly by the app.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-13
- **Control:** Incomplete multipart uploads have bounded expiration and cleanup.
- **Verify:** Inspect storage lifecycle and job cleanup.
- **Acceptance:** Incomplete multipart uploads have bounded expiration and cleanup.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-14
- **Control:** A stored file is immutable or versioned if it is referenced by a security-sensitive decision.
- **Verify:** Review object references and update policy.
- **Acceptance:** A stored file is immutable or versioned if it is referenced by a security-sensitive decision.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-15
- **Control:** Document preview generation uses isolation appropriate to untrusted content.
- **Verify:** Inspect process/container permissions and resource limits.
- **Acceptance:** Document preview generation uses isolation appropriate to untrusted content.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-16
- **Control:** File deletion removes or expires thumbnails, derived previews and metadata as required.
- **Verify:** Trace deletion and synthetic related-object cleanup.
- **Acceptance:** File deletion removes or expires thumbnails, derived previews and metadata as required.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-17
- **Control:** Archive extraction checks resolved output paths remain within isolated extraction root.
- **Verify:** Review extraction library and synthetic safe boundary fixtures.
- **Acceptance:** Archive extraction checks resolved output paths remain within isolated extraction root.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-18
- **Control:** Archive and compressed content expansion is bounded by bytes, count and time.
- **Verify:** Inspect parser/resource settings and approved small synthetic test.
- **Acceptance:** Archive and compressed content expansion is bounded by bytes, count and time.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).

### FILE-19
- **Control:** A content disposition and MIME policy prevents untrusted downloadable files rendering as active application content.
- **Verify:** Review serving headers and fixture responses.
- **Acceptance:** A content disposition and MIME policy prevents untrusted downloadable files rendering as active application content.
- **Status:** NOT TESTED (baseline; instantiate by asset/flow/environment).
