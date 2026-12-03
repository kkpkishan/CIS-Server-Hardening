# Control coverage

Every recommendation of every extracted CIS benchmark is in the Ansible data. *Remediated* means the role has a task that fixes it (and checks it in scan mode); *checked only* means the role runs the CIS audit commands and reports the result without changing the server; *manual* means CIS marks it Manual or it needs a site decision, so it is reported for review.

| Benchmark | Recommendations | Remediated | Checked only | Manual | Details |
|---|---|---|---|---|---|
| CIS Amazon Linux 2014.09-2015.03 v1.1.0 | 202 | 84 | 114 | 4 | [amazon_linux_2014.09_2015.03_v1.1.0_archive](amazon_linux_2014.09_2015.03_v1.1.0_archive.md) |
| CIS Amazon Linux 2014.09 Benchmark v1.0.0 | 202 | 84 | 114 | 4 | [amazon_linux_2014.09_v1.0.0](amazon_linux_2014.09_v1.0.0.md) |
| CIS Amazon Linux 2023 Benchmark v2.0.0 | 342 | 321 | 12 | 9 | [amazon_linux_2023_v2.0.0](amazon_linux_2023_v2.0.0.md) |
| CIS Amazon Linux 2 STIG Benchmark v2.0.0 | 380 | 268 | 82 | 30 | [amazon_linux_2_stig_v2.0.0](amazon_linux_2_stig_v2.0.0.md) |
| CIS Amazon Linux 2 STIG Benchmark v2.0.1 | 380 | 268 | 82 | 30 | [amazon_linux_2_stig_v2.0.1](amazon_linux_2_stig_v2.0.1.md) |
| CIS Amazon Linux 2 Benchmark v4.0.0 | 287 | 272 | 6 | 9 | [amazon_linux_2_v4.0.0](amazon_linux_2_v4.0.0.md) |
| CIS Amazon Linux Benchmark v2.0.0 | 215 | 189 | 19 | 7 | [amazon_linux_v2.0.0_archive](amazon_linux_v2.0.0_archive.md) |
| CIS Amazon Linux Benchmark v2.1.0 | 216 | 190 | 19 | 7 | [amazon_linux_v2.1.0_archive](amazon_linux_v2.1.0_archive.md) |
| CIS Bottlerocket Benchmark v1.0.0 | 28 | 0 | 0 | 0 | [bottlerocket_v1.0.0_pdf](bottlerocket_v1.0.0_pdf.md) |
| CIS Debian Linux 10 Benchmark v1.0.0 | 235 | 215 | 13 | 7 | [debian_linux_10_v1.0.0_archive](debian_linux_10_v1.0.0_archive.md) |
| CIS Debian Linux 10 Benchmark v2.0.0 | 285 | 263 | 12 | 10 | [debian_linux_10_v2.0.0_archive](debian_linux_10_v2.0.0_archive.md) |
| CIS Debian Linux 11 STIG Benchmark v1.0.0 | 387 | 295 | 70 | 22 | [debian_linux_11_stig_v1.0.0_final_update](debian_linux_11_stig_v1.0.0_final_update.md) |
| CIS Debian Linux 11 Benchmark v1.0.0 | 279 | 261 | 9 | 9 | [debian_linux_11_v1.0.0_archive](debian_linux_11_v1.0.0_archive.md) |
| CIS Debian Linux 11 Benchmark v2.0.0 | 300 | 287 | 4 | 9 | [debian_linux_11_v2.0.0](debian_linux_11_v2.0.0.md) |
| CIS Debian Linux 12 Benchmark v2.0.0 | 333 | 319 | 5 | 9 | [debian_linux_12_v2.0.0](debian_linux_12_v2.0.0.md) |
| CIS Debian Linux 13 Benchmark v1.1.0 | 350 | 328 | 13 | 9 | [debian_linux_13_v1.1.0](debian_linux_13_v1.1.0.md) |
| CIS Debian Linux 9 Benchmark v1.0.1 | 218 | 193 | 18 | 7 | [debian_linux_9_v1.0.1_archive](debian_linux_9_v1.0.1_archive.md) |
| CIS Azure Compute Microsoft Windows Server 2019 Benchmark v1.0.0 | 250 | 219 | 31 | 0 | [azure_compute_microsoft_windows_server_2019_v1.0.0._archive](azure_compute_microsoft_windows_server_2019_v1.0.0._archive.md) |
| CIS Microsoft Windows Server 2003 Benchmark [imported] v3.1.0 | 220 | 100 | 117 | 3 | [microsoft_windows_server_2003_imported_v3.1.0_archive](microsoft_windows_server_2003_imported_v3.1.0_archive.md) |
| CIS Microsoft Windows Server 2008 (non-R2) Benchmark v3.0.0 | 293 | 247 | 46 | 0 | [microsoft_windows_server_2008_non_r2_v3.0.0](microsoft_windows_server_2008_non_r2_v3.0.0.md) |
| CIS Microsoft Windows Server 2008 (non-R2) Benchmark v3.3.0 | 317 | 294 | 23 | 0 | [microsoft_windows_server_2008_non_r2_v3.3.0_archive](microsoft_windows_server_2008_non_r2_v3.3.0_archive.md) |
| CIS Microsoft Windows Server 2008 R2 Benchmark v3.2.0 | 327 | 270 | 57 | 0 | [microsoft_windows_server_2008_r2_v3.2.0_archive](microsoft_windows_server_2008_r2_v3.2.0_archive.md) |
| CIS Microsoft Windows Server 2008 R2 Benchmark v3.3.0 | 336 | 283 | 53 | 0 | [microsoft_windows_server_2008_r2_v3.3.0_archive](microsoft_windows_server_2008_r2_v3.3.0_archive.md) |
| CIS Microsoft Windows Server 2012 (non-R2) Benchmark v2.0.0 | 312 | 262 | 50 | 0 | [microsoft_windows_server_2012_non_r2_v2.0.0](microsoft_windows_server_2012_non_r2_v2.0.0.md) |
| CIS Microsoft Windows Server 2012 (non-R2) Benchmark v2.4.0 | 354 | 301 | 53 | 0 | [microsoft_windows_server_2012_non_r2_v2.4.0_archive](microsoft_windows_server_2012_non_r2_v2.4.0_archive.md) |
| CIS Microsoft Windows Server 2012 (non-R2) Benchmark v3.0.0 | 355 | 333 | 22 | 0 | [microsoft_windows_server_2012_non_r2_v3.0.0_archive](microsoft_windows_server_2012_non_r2_v3.0.0_archive.md) |
| CIS Microsoft Windows Server 2012 R2 v1.0.0 | 215 | 162 | 53 | 0 | [microsoft_windows_server_2012_r2_v1.0.0](microsoft_windows_server_2012_r2_v1.0.0.md) |
| CIS Microsoft Windows Server 2012 R2 v1.1.0 | 238 | 186 | 52 | 0 | [microsoft_windows_server_2012_r2_v1.1.0](microsoft_windows_server_2012_r2_v1.1.0.md) |
| CIS Microsoft Windows Server 2012 R2 v2.0.0 | 301 | 245 | 56 | 0 | [microsoft_windows_server_2012_r2_v2.0.0](microsoft_windows_server_2012_r2_v2.0.0.md) |
| CIS Microsoft Windows Server 2012 R2 v2.1.0 | 309 | 257 | 52 | 0 | [microsoft_windows_server_2012_r2_v2.1.0](microsoft_windows_server_2012_r2_v2.1.0.md) |
| CIS Microsoft Windows Server 2012 R2 Benchmark v2.2.0 | 318 | 268 | 50 | 0 | [microsoft_windows_server_2012_r2_v2.2.0](microsoft_windows_server_2012_r2_v2.2.0.md) |
| CIS Microsoft Windows Server 2012 R2 Benchmark v2.2.1 | 321 | 270 | 51 | 0 | [microsoft_windows_server_2012_r2_v2.2.1_archive](microsoft_windows_server_2012_r2_v2.2.1_archive.md) |
| CIS Microsoft Windows Server 2012 R2 Benchmark v2.3.0 | 329 | 278 | 51 | 0 | [microsoft_windows_server_2012_r2_v2.3.0_archive](microsoft_windows_server_2012_r2_v2.3.0_archive.md) |
| CIS Microsoft Windows Server 2012 R2 Benchmark v2.4.0 | 348 | 290 | 58 | 0 | [microsoft_windows_server_2012_r2_v2.4.0_archive](microsoft_windows_server_2012_r2_v2.4.0_archive.md) |
| CIS Microsoft Windows Server 2012 R2 Benchmark v2.5.0 | 354 | 302 | 52 | 0 | [microsoft_windows_server_2012_r2_v2.5.0_archive](microsoft_windows_server_2012_r2_v2.5.0_archive.md) |
| CIS Microsoft Windows Server 2012 R2 Benchmark v2.6.0 | 359 | 306 | 53 | 0 | [microsoft_windows_server_2012_r2_v2.6.0_archive](microsoft_windows_server_2012_r2_v2.6.0_archive.md) |
| CIS Microsoft Windows Server 2012 R2 Benchmark v3.0.0 | 363 | 341 | 22 | 0 | [microsoft_windows_server_2012_r2_v3.0.0_archive](microsoft_windows_server_2012_r2_v3.0.0_archive.md) |
| CIS Microsoft Windows Server 2012 v 1.0.0 0 1 - 3 1 - 2013 | 245 | 115 | 130 | 0 | [microsoft_windows_server_2012_v1.0.0_archive](microsoft_windows_server_2012_v1.0.0_archive.md) |
| CIS Microsoft Windows Server 2016 STIG Benchmark v3.0.0 | 521 | 425 | 28 | 68 | [microsoft_windows_server_2016_stig_v3.0.0](microsoft_windows_server_2016_stig_v3.0.0.md) |
| CIS Microsoft Windows Server 2016 Benchmark v4.0.0 | 422 | 404 | 18 | 0 | [microsoft_windows_server_2016_v4.0.0](microsoft_windows_server_2016_v4.0.0.md) |
| CIS Microsoft Windows Server 2019 Stand-alone v2.0.0 | 356 | 341 | 15 | 0 | [microsoft_windows_server_2019_stand_alone_v2.0.0](microsoft_windows_server_2019_stand_alone_v2.0.0.md) |
| CIS Microsoft Windows Server 2019 Stand-alone v4.0.0 | 363 | 348 | 15 | 0 | [microsoft_windows_server_2019_stand_alone_v4.0.0](microsoft_windows_server_2019_stand_alone_v4.0.0.md) |
| CIS Microsoft Windows Server 2019 STIG Benchmark v3.0.0 | 528 | 429 | 31 | 68 | [microsoft_windows_server_2019_stig_v3.0.0](microsoft_windows_server_2019_stig_v3.0.0.md) |
| CIS Microsoft Windows Server 2019 Benchmark v5.0.1 | 400 | 383 | 17 | 0 | [microsoft_windows_server_2019_v5.0.1](microsoft_windows_server_2019_v5.0.1.md) |
| CIS Microsoft Windows Server 2022 Stand-alone Benchmark v2.0.0 | 342 | 326 | 16 | 0 | [microsoft_windows_server_2022_stand_alone_v2.0.0](microsoft_windows_server_2022_stand_alone_v2.0.0.md) |
| CIS Microsoft Windows Server 2022 Stand-alone Benchmark v2.0.1 | 342 | 326 | 16 | 0 | [microsoft_windows_server_2022_stand_alone_v2.0.1](microsoft_windows_server_2022_stand_alone_v2.0.1.md) |
| CIS Microsoft Windows Server 2022 STIG Benchmark v1.0.0 | 533 | 432 | 33 | 68 | [microsoft_windows_server_2022_stig_v1.0.0_archive](microsoft_windows_server_2022_stig_v1.0.0_archive.md) |
| CIS Microsoft Windows Server 2022 STIG Benchmark v2.0.0 | 540 | 441 | 31 | 68 | [microsoft_windows_server_2022_stig_v2.0.0](microsoft_windows_server_2022_stig_v2.0.0.md) |
| CIS Microsoft Windows Server 2022 Benchmark v5.1.0 | 408 | 391 | 17 | 0 | [microsoft_windows_server_2022_v5.1.0](microsoft_windows_server_2022_v5.1.0.md) |
| CIS Microsoft Windows Server 2025 Stand-alone v2.0.0 | 361 | 344 | 17 | 0 | [microsoft_windows_server_2025_stand_alone_v2.0.0](microsoft_windows_server_2025_stand_alone_v2.0.0.md) |
| CIS Microsoft Windows Server 2025 Benchmark v2.1.1 | 428 | 408 | 20 | 0 | [microsoft_windows_server_2025_v2.1.1](microsoft_windows_server_2025_v2.1.1.md) |
| CIS Red Hat Enterprise Linux 10 Benchmark v1.0.1 | 328 | 311 | 7 | 10 | [red_hat_enterprise_linux_10_v1.0.1](red_hat_enterprise_linux_10_v1.0.1.md) |
| CIS Red Hat Enterprise Linux 8 STIG Benchmark v2.0.0 | 556 | 352 | 166 | 38 | [red_hat_enterprise_linux_8_stig_v2.0.0](red_hat_enterprise_linux_8_stig_v2.0.0.md) |
| CIS Red Hat Enterprise Linux 8 Benchmark v4.0.0 | 322 | 306 | 6 | 10 | [red_hat_enterprise_linux_8_v4.0.0](red_hat_enterprise_linux_8_v4.0.0.md) |
| CIS Red Hat Enterprise Linux 9 STIG Benchmark v1.0.0 | 452 | 134 | 265 | 53 | [red_hat_enterprise_linux_9_stig_v1.0.0](red_hat_enterprise_linux_9_stig_v1.0.0.md) |
| CIS Red Hat Enterprise Linux 9 Benchmark v3.0.0 | 352 | 331 | 12 | 9 | [red_hat_enterprise_linux_9_v3.0.0](red_hat_enterprise_linux_9_v3.0.0.md) |
| CIS Rocky Linux 10 Benchmark v1.0.0 | 328 | 311 | 7 | 10 | [rocky_linux_10_v1.0.0](rocky_linux_10_v1.0.0.md) |
| CIS Rocky Linux 8 Benchmark v3.0.0 | 322 | 306 | 6 | 10 | [rocky_linux_8_v3.0.0](rocky_linux_8_v3.0.0.md) |
| CIS Rocky Linux 9 Benchmark v3.0.0 | 352 | 331 | 12 | 9 | [rocky_linux_9_v3.0.0](rocky_linux_9_v3.0.0.md) |
| CIS SUSE Linux Enterprise 11 Benchmark v2.1.1 | 222 | 192 | 19 | 11 | [suse_linux_enterprise_11_v2.1.1](suse_linux_enterprise_11_v2.1.1.md) |
| CIS SUSE Linux Enterprise 12 Benchmark v2.0.0 | 221 | 191 | 23 | 7 | [suse_linux_enterprise_12_v2.0.0](suse_linux_enterprise_12_v2.0.0.md) |
| CIS SUSE Linux Enterprise 12 Benchmark v3.0.0 | 214 | 199 | 6 | 9 | [suse_linux_enterprise_12_v3.0.0_archive](suse_linux_enterprise_12_v3.0.0_archive.md) |
| CIS SUSE Linux Enterprise 12 Benchmark v3.1.0 | 214 | 197 | 7 | 10 | [suse_linux_enterprise_12_v3.1.0_archive](suse_linux_enterprise_12_v3.1.0_archive.md) |
| CIS SUSE Linux Enterprise 12 Benchmark v3.2.0 | 214 | 197 | 7 | 10 | [suse_linux_enterprise_12_v3.2.0](suse_linux_enterprise_12_v3.2.0.md) |
| CIS SUSE Linux Enterprise 12 Benchmark v3.2.1 | 214 | 197 | 7 | 10 | [suse_linux_enterprise_12_v3.2.1](suse_linux_enterprise_12_v3.2.1.md) |
| CIS SUSE Linux Enterprise 15 Benchmark v3.0.0 | 325 | 311 | 4 | 10 | [suse_linux_enterprise_15_v3.0.0](suse_linux_enterprise_15_v3.0.0.md) |
| CIS SUSE Linux Enterprise 16 Benchmark v1.0.0 | 336 | 316 | 10 | 10 | [suse_linux_enterprise_16_v1.0.0](suse_linux_enterprise_16_v1.0.0.md) |
| CIS SUSE Linux Enterprise Server 12 v1.0.0 | 193 | 86 | 102 | 5 | [suse_linux_enterprise_server_12_v1.0.0_archive](suse_linux_enterprise_server_12_v1.0.0_archive.md) |
| CIS Ubuntu 12.04 LTS Server Benchmark v1.1.0 | 182 | 83 | 94 | 5 | [ubuntu_12.04_server_v1.1.0_archive](ubuntu_12.04_server_v1.1.0_archive.md) |
| CIS Ubuntu Linux 14.04 LTS Benchmark v2.1.0 | 220 | 190 | 23 | 7 | [ubuntu_linux_14.04_v2.1.0_archive](ubuntu_linux_14.04_v2.1.0_archive.md) |
| CIS Ubuntu Linux 16.04 LTS Benchmark v2.0.0 | 243 | 223 | 10 | 10 | [ubuntu_linux_16.04_v2.0.0_archive](ubuntu_linux_16.04_v2.0.0_archive.md) |
| CIS Ubuntu Linux 18.04 LTS Benchmark v2.0.1 | 241 | 216 | 19 | 6 | [ubuntu_linux_18.04_v2.0.1_archive](ubuntu_linux_18.04_v2.0.1_archive.md) |
| CIS Ubuntu Linux 18.04 LTS Benchmark v2.2.0 | 282 | 262 | 10 | 10 | [ubuntu_linux_18.04_v2.2.0](ubuntu_linux_18.04_v2.2.0.md) |
| CIS Ubuntu Linux 20.04 LTS STIG Benchmark v2.0.0 | 389 | 295 | 72 | 22 | [ubuntu_linux_20.04_stig_v2.0.0](ubuntu_linux_20.04_stig_v2.0.0.md) |
| CIS Ubuntu Linux 20.04 LTS Benchmark v3.0.0 | 313 | 299 | 4 | 10 | [ubuntu_linux_20.04_v3.0.0](ubuntu_linux_20.04_v3.0.0.md) |
| CIS Ubuntu Linux 22.04 LTS STIG Benchmark v1.0.0 | 179 | 62 | 105 | 12 | [ubuntu_linux_22.04_stig_v1.0.0](ubuntu_linux_22.04_stig_v1.0.0.md) |
| CIS Ubuntu Linux 22.04 LTS Benchmark v3.0.0 | 306 | 292 | 4 | 10 | [ubuntu_linux_22.04_v3.0.0](ubuntu_linux_22.04_v3.0.0.md) |
| CIS Ubuntu Linux 24.04 LTS STIG Benchmark v1.0.0 | 188 | 66 | 107 | 15 | [ubuntu_linux_24.04_stig_v1.0.0](ubuntu_linux_24.04_stig_v1.0.0.md) |
| CIS Ubuntu Linux 24.04 LTS Benchmark v2.0.0 | 332 | 318 | 5 | 9 | [ubuntu_linux_24.04_v2.0.0](ubuntu_linux_24.04_v2.0.0.md) |
| CIS Ubuntu Linux 26.04 LTS Benchmark v1.0.0 | 350 | 328 | 13 | 9 | [ubuntu_linux_26.04_v1.0.0](ubuntu_linux_26.04_v1.0.0.md) |

Total: 25037 recommendations, 21066 remediated by Ansible (84.1%).
