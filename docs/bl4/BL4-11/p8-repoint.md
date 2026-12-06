# P8 data fix — Standard G1 reviews re-pointed to standard rows (BL4-11)

Run 2026-12-05 19:5x CT (2026-12-06 01:5x UTC) through the Supabase MCP connector, one statement, additive only:
no DELETE, no sign-off touched (`briefing_signoff` = 0 rows before and after).

| | count |
|---|---|
| `bl4-g1` G1-AUTO reviews with `tier=standard` sitting on a non-standard row | 36 (27 deep, 9 profile; 35 PASS, 1 FAIL = OpenAI) |
| standard company rows that already existed for those companies | 0 |
| `briefings` rows created (tier `standard`, status `planned`, `briefing_type` `company`) | 36 |
| G1 reviews re-pointed (note appended with the old briefing id and tier) | 36 |
| `bl4_briefs` (tier standard) re-pointed with their review | 31 (Dominion, GE Vernova, KKR, Tesla, OpenAI have no stored brief) |
| other reviews of those briefs (G3-XCHECK) re-pointed so review and brief agree | 12 |

After: 0 standard reviews on another tier's row; 0 `bl4_briefs` whose tier differs from its briefing row; 0 reviews
whose `bl4_brief_id` points at a brief of another briefing row. Myke's figure was 23 deep as of 5 Dec; four deep and
nine profile placements were recorded after that count. The OpenAI FAIL review was moved too (the defect is the tier,
not the result). The old deep and profile rows are untouched.

Mapping (company_uid · old briefing · old tier → new standard briefing · review):
- Alibaba Group · cmp_ffccc52b393d6a9b · c66b6464-5c64-4a8e-98f6-d9f5ada4d619 · profile → a18f8cf4-6adc-4ee5-baed-b1c7f0ba3385 · d3d44c70-41ef-4baa-8fd2-88ea3a513c8c
- Amazon · cmp_471d41bfea8b0180 · 31f796ec-b6db-4e56-8a51-e53db9a2c440 · deep → 9f212cd4-aaeb-43a4-b0c0-f7754e8994ab · 7be31964-f0f4-4ba1-804e-c9fc78c7b2c5
- AMD · cmp_5dc984e2aef527ea · d82d86d9-df69-494c-9e9b-b6faf16512c0 · deep → 7a900dd6-b5d9-4fd7-b2d4-6a396ebad293 · 463c4e4a-734f-4640-a2e2-202d4dc6362f
- Anthropic · cmp_556dcd26a54fb752 · dbab3d23-6723-405a-852f-e197edae7fc9 · deep → 0ee78efd-118d-4f60-a0b2-ada1ce884043 · ba2ab2d0-f039-4473-a3eb-aec7f3229de0
- Apple · cmp_1f3870be274f6c49 · a0c06adb-fbf8-4d6b-8dcc-c007ed9f3b59 · deep → 9b900f70-c56c-4679-b899-bf52d9e064f1 · 53e97218-ddf1-4def-b2fb-692ec6297a79
- Applied Digital · cmp_dd683466625f4131 · f017da1f-4862-4759-935e-5f80fafeccbb · deep → 0dd1e75f-7d28-4fa4-b0ee-3a4ce18aea4e · 254614d4-4061-46c7-af92-334d71564b79
- Blackstone · cmp_aad787abb88334f6 · 9da2d8b2-9348-4264-8de8-a1d54955ac61 · deep → 4c6f684a-55b2-4f6d-bfca-54ce4c08e0ce · 1979b6b0-af19-4d58-bf54-9165e7af8ac4
- Bloom Energy · cmp_80917ea994b96de6 · a4c2bcef-b87f-4e3f-b2a1-51c3242d5b05 · deep → 4b5b7105-8817-43c6-9587-de3d92060b01 · e5d34a14-8eb0-4970-95fc-a88d7906232b
- Broadcom · cmp_e7fe7b2de018e182 · eb4304f6-47c1-4d1d-8069-2cb3c0816864 · deep → f7e814b8-f4fd-4728-8d6c-e093912237e4 · 8756e339-d0a5-4489-822c-85a068cc99d0
- CBRE · cmp_dfa5d29213d57663 · c7734f32-b781-428c-b776-0357af9da9eb · deep → d97c6031-c5c6-4925-a154-a6e239896bc4 · 9b5cb927-2e0b-47e2-b030-aef2c24f4bb2
- CoreWeave · cmp_115f2b3f0dc7f35f · 41d4c4e2-53da-4098-8ed4-8b22481857ec · deep → 3dc4a481-fc0b-477e-af2c-df5830b91ccc · 85b72de5-703f-4c1d-8d24-0cdef3ef3d52
- Dominion Energy · cmp_b5a9d868ced8db17 · 5dc6ef6e-db50-487b-bf1d-7d26d46c259d · deep → 4a01c944-4db1-4e8f-af14-fa25dfafe58c · bdeb0c0e-d627-4589-88e7-a9d4a5c96485
- Eaton · cmp_8e6e0bfaf3487255 · 4eb849c7-06e4-4c53-82c8-f618babda120 · deep → 36e0eb3b-17ae-4ecc-bc35-1544fd6f5a0b · 10033f72-7266-46dd-a76e-913bfd173fbb
- Equinix · cmp_54190397c4d8086b · d3eec7e5-d8d2-472a-a215-7cff3f983e95 · deep → 2835bf1d-395f-423d-98b0-07a9cc605904 · 19d35c12-ff98-4998-a800-e1aa95b3e32e
- GE Vernova · cmp_2139839d8a759c4d · a877d876-6e69-4373-8ed3-bbcac54e254c · deep → 496ac280-e81e-4922-a05a-27415e261c93 · e3566ff6-d24b-44ac-a4ad-62e715d3e529
- Hewlett Packard Enterprise · cmp_852f8601626f44eb · 584949ab-3c76-46a9-8972-e8980f863bbb · profile → 257fda7b-2c31-4ed8-988e-39915492041c · 98168ec7-a076-4550-9257-2931b22cd420
- IBM · cmp_e757fd4fedc4fe82 · 7800dd07-dc7e-47e8-8066-829a1698498c · profile → 25226de5-6bc8-4bdb-931d-82c7601e183f · dea4a529-ae90-4e9e-b721-7ba87d59d31a
- Intel · cmp_4e5bbaeafc82ab7a · 98a75293-4ece-4a91-b9d5-44a2fe942e28 · deep → 18c3d038-c5dc-4bf7-9c8c-8698c44aa8bc · f21cb061-2dc7-43f6-aeec-bdbc4e89df4f
- JLL · cmp_e9dbd0ab151d5957 · 85d719a8-2786-42a7-b9ea-678ca959e032 · deep → 9c60175c-62e8-44da-8fbb-297ea7af917d · 2e88a2c3-4091-43c2-9180-6380a0577ad1
- KKR · cmp_18b38bcbe603c320 · acf86f2f-9acc-4482-94e7-797e690ba793 · deep → e56ad48f-4b6b-4256-b0a2-9c0f572db0ce · 279fc757-b72c-4dd5-8efd-1204a31c8fd5
- Meta · cmp_e9a23cbc45515895 · 23d0bbb9-737d-4aec-9514-9f51bdc92101 · deep → 9150440e-bfe6-4661-93fa-1238b3b3249e · 0ccccc9e-6dd9-4459-86af-bdf5ff601f5a
- Micron Technology · cmp_1a1e94a43a2ffe90 · e648ea4d-f6a2-439b-b40e-eaad7d0078ae · profile → 77aa393b-4455-4074-b876-ee86047b011f · 0c967cf0-f4d0-4d86-bc7d-09085024f8da
- Nebius · cmp_fe1704f586646f14 · d924f066-9e2f-4353-af3c-cdc55eaf8114 · deep → 2d259198-91d5-4d30-af68-4b10cda4679b · d70cc57e-dfc8-4997-8595-53f74c010688
- Nokia · cmp_0c23a8bf29a191f1 · afe048bb-d3ff-427a-9008-28e601b5b568 · profile → f7cdd352-d497-4056-b23b-6fd27d2bae83 · bb1bdf31-0d03-4e27-9460-b33de65d5d68
- NVIDIA · cmp_540df7f83845146f · 3feb40ac-2fab-47a9-bcec-b9657353eb8e · deep → 6686a537-3b74-477b-b33f-37d7a767a6d0 · 009f15f0-65c5-4d5b-8e36-ee12e18fee32
- OpenAI · cmp_2c6ee24b09816a6f · 0e1edc01-7e1f-49ee-b76d-200939fa62e4 · deep → b8d9382c-3184-4807-8f30-fe6aa1cd6771 · 248d8268-de5c-4a7b-b36e-0bdf8ee12a08
- Oracle · cmp_a189c633d9995e11 · 41b23420-8f80-4394-bc7c-9817d7a947ae · deep → a159ed91-b91f-4892-ac95-fa91d7aecd88 · 125b7868-0147-4b7b-a8c5-ae26d8d882ea
- Qualcomm · cmp_322699d7a0d31ab3 · 6c8dcf50-1ea7-4e8e-ba7d-ed8255c862c3 · profile → 07e5fa1b-65e0-4f2c-a43a-8b6699e8f46a · 857c2d09-8585-41c1-901d-ff625e2bd0b9
- Schneider Electric · cmp_7db0849ddbf577d5 · 0b6812b8-61cd-45b8-a6b6-fb3a66877cd0 · deep → 3069fd3c-e6d7-40c9-a765-d6e22d14ce82 · 2f423bb9-9757-4f95-a709-fb045050ab5f
- Siemens · cmp_1c8491a30d62d3d3 · a96cbfb0-4eac-4f4b-acd6-d2965e00a9e2 · deep → 65367dc1-feb6-4bcc-baab-9e814c22ee33 · 6e8f78e0-9b42-4210-8ef3-ccb8d31bf443
- SK hynix · cmp_d9a49958cd1d5ddf · fc7ebab6-cd90-4ffa-aba7-c22d447de6b3 · profile → e079284e-7b31-4d5e-99db-ab2eba0904a1 · 2e2a2f2a-32ec-4a36-902c-30fa336e04a2
- SoftBank Group · cmp_5e6b3e7c4ac796fe · dd60b7b9-0af1-4063-a8af-f2eb329187e9 · deep → 40ad5b79-fbbf-42cb-800f-e33e1460e64c · 8c3815f4-64d3-4061-845b-b4710c01c612
- SpaceX · cmp_afce635c8570dc5c · 07e52875-74f5-44e0-830b-469a3a7965f3 · profile → 751a1330-5188-4285-82cc-04d516ecb6a1 · 19ad9f48-b264-44ea-b56d-64561cb5e567
- Tesla · cmp_bc250e0d83c37b09 · b0e924fa-100b-45cf-a8b8-31eb33dfbb51 · profile → f49338c6-54f2-4cea-81b1-5a00352d4de1 · c0712cd9-54c2-47f9-a043-5608d5dd7308
- TSMC · cmp_dbcb5386990857bf · dadca0a2-6a83-49ee-93a3-e84cd8f68ae7 · deep → 92d82e3e-d6d0-4a8a-8e08-7135b770caef · 618d9f24-1622-4052-bd5b-5949ea512232
- Vertiv · cmp_c05939f26a0a038d · 0b56bcb2-424e-440e-83f0-3c82204b84a2 · deep → bea1c5e1-9b58-4cfc-8240-08be4f97575a · 9a05e789-32f8-4c3a-822c-96096e904fe8
