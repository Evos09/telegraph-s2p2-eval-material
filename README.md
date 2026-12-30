# Telegraph Season II Part 2 — Evaluation Pool Material Verification & Inventory

**Track:** Evaluation Pool Material (`EVAL`)
**Submitter Wallet:** `0xeDD64Ad1AB5310f17036b033e938D1133f35CbC0`
**GitHub Handle:** `Evos09`
**Network / Node:** Ethereum Sepolia (`eip155:11155111`) · `https://devnode.telegraphprotocol.com`
**Privacy Notice:** Per Telegraph Season II Part 2 rules, **no hidden evaluation prompt, reference truth, or preference-pair text is published in this repository**. This repository contains only public verification metadata (`row_hash`es, Hackathon submission IDs, public no-key truth-source endpoint URLs, MCP evidence, and a live verification script).

## Summary

| Metric | Verified Count |
|---|---:|
| Live-tested no-key public `truth_source` APIs (`status: eligible` / `admitted`) | **49** |
| Network intents unlocked across `min_submitters = 3` (`ts_sub: 2 -> 3`) | **13** |
| Registered judgment `preference_pair` intents (`>= 6` verified rows each) | **40** |
| Verified `preference_pair` rows (registered batches / total incl. pilots) | **394 / 403** |
| **Total live-verified Evaluation Pool rows** | **452** |
| **Official signed Hackathon `EVAL` submissions** | **89** |
| **Telegraph Season II Part 2 Missions covered** | **18 / 18 (100%)** |

## Reproduce & Verify Live (1 Command)

```bash
python verify_live.py
# Optional: also live-probe all 49 public no-key truth-source endpoints
python verify_live.py --check-apis
```

## Telegraph MCP Usage Evidence

- **Server:** `@telegraphprotocol/telegraph-protocol-mcp@2.4.5` (stdio transport)
- **Target:** `https://devnode.telegraphprotocol.com` (`eip155:11155111`)
- **Wallet:** `0xeDD64Ad1AB5310f17036b033e938D1133f35CbC0` (funded with `5.00` Sepolia test USDC via Anjoman faucet)
- **Verified tool calls:** `telegraph_intent(STOCK_PRICE_ASX_EQUITY)`, `telegraph_ranking(STOCK_PRICE_ASX_EQUITY, limit=5)`, `telegraph_account()`.

## 1. Live-Verified Public Truth Sources (49 Verified)

| Intent | Public No-Key Provider | `row_hash` | Hackathon `submission_id` | Missions |
|---|---|---|---|---|
| `STOCK_PRICE_ASX_EQUITY` | Yahoo Finance ASX Chart API | `b1e87b71144a...` | `de431a16-67b1-4323-9837-079c8bb9cf37` | exchange, institutional-markets |
| `PORT_SCAN_AUDIT_GENERAL` | None | `f695bfe59af3...` | `999b36b0-88e6-4ae1-8922-e0faa51ebf06` | model-economy, autonomous-systems |
| `THREAT_IP_REPUTATION_GENERAL` | None | `8b3b6aae894e...` | `4138b56b-e81f-490d-8652-c3aa671763d8` | stablecoin, exchange |
| `API_HEALTH_CHECK_GENERAL` | None | `72fccfb7b67f...` | `5c62e2cb-8702-4867-8f92-be7ed10b9fd2` | consumer-automation, autonomous-systems |
| `SERVER_UPTIME_MONITOR_GENERAL` | None | `0e9bbbb660b4...` | `fbc7aa26-3f98-4910-aec1-36853bf7dfd2` | consumer-automation, mining-and-power |
| `STORM_ALERT_GENERAL` | None | `7d587d94ea14...` | `aaa04126-495b-4e1e-8e6b-2010727c13e1` | resources-and-agriculture, autonomous-systems |
| `CRYPTO_TRANSFER_VERIFY_GENERAL` | None | `4229a771f557...` | `a6c2d82e-32f3-4b95-9f8b-75208d15c767` | web3-defi, exchange |
| `CROSS_CHAIN_STATE_VERIFY_GENERAL` | None | `c236a6b4b3fb...` | `5477ff9c-7284-46e7-a034-9b9de240095f` | stablecoin, web3-defi |
| `RESEARCH_QUERY_GENERAL` | None | `e20fd812a1d1...` | `0f9707b1-5578-4a36-acdd-4c110876e435` | science-engineering, healthcare-life-sciences |
| `FACT_CHECK_GENERAL` | None | `562c38679072...` | `d69c553d-4961-4a8f-b542-3579ce8c6d92` | consumer-platform, science-engineering |
| `EVENT_OUTCOME_RESOLUTION_GENERAL` | None | `63d146857b1d...` | `aaa202bb-1137-4c00-8c1f-e0d187ddc316` | web3-defi, institutional-markets |
| `B2B_IDENTITY_ENRICHMENT_GENERAL` | None | `0533a57ba358...` | `9fb3a853-772a-4f59-8886-55f7ce404566` | institutional-markets, business-commerce |
| `CODE_PATCH_VERIFY_GENERAL` | None | `1997de241a8f...` | `a6f847d1-15f2-4d40-bddc-a5d54ce8beb2` | model-economy, science-engineering |
| `PAYMENT_METHOD_VERIFY_GENERAL` | None | `1c908269516e...` | `8480df9a-abb1-4909-a7e6-d6f6a256b07d` | stablecoin, business-commerce |
| `NEWS_SEARCH_GENERAL` | None | `fc77f6ddb1c7...` | `28d6675d-9c9c-4f58-9910-8ab3fd7765df` | business-commerce, conflict-intelligence |
| `NEWS_HEADLINES_GENERAL` | None | `6158d86b1660...` | `b41f7e7a-ddb0-4d20-8b3c-5ca13f807707` | consumer-platform, business-commerce |
| `TRANSACTION_RISK_GENERAL` | None | `7fb413b3e7e1...` | `edb77fad-824a-497e-8706-fe946dbb51b0` | stablecoin, mining-and-power |
| `SMART_CONTRACT_AUDIT_GENERAL` | None | `ac9afdf329eb...` | `fcf17af1-6ba7-4f97-bc75-cd09ef679249` | exchange, web3-defi |
| `SECURITY_REVIEW_GENERAL` | None | `bdf06580cec2...` | `33428002-b9ac-413b-a4a2-913b93712af3` | model-economy, exchange |
| `LOAN_INTEREST_RATE_QUOTE_GENERAL` | None | `d719b6882c63...` | `17a37842-f4c4-4f5d-8b18-6ef5f8714a4c` | institutional-markets, asset-management |
| `OPTIMAL_EXECUTION_ROUTE_GENERAL` | None | `d8492e118310...` | `74bd9303-04dc-4ed5-a041-1d53ea004198` | web3-defi, exchange |
| `WASH_TRADING_DETECTION_GENERAL` | None | `a7eaa80f10c5...` | `9710f051-4278-4f06-8f37-94b5d47ea5c1` | exchange, web3-defi |
| `STOCK_PRICE_US_EQUITY` | None | `e557c9c44c83...` | `1d72f2d9-75ef-4efb-ae3c-8dfe0119d30a` | asset-management, institutional-markets |
| `FX_NOW_EUR` | None | `c0f98b8676b6...` | `59bb16bf-d80d-4143-9205-cc193f00f2ac` | institutional-markets, stablecoin |
| `CURRENCY_EXCHANGE_CONVERT` | None | `a0939b27c5c3...` | `8ed7d407-d742-4f43-a489-341b25d64948` | personal-agent, business-commerce |
| `CRYPTO_PRICE_USD` | None | `19b8b9ad7b3f...` | `219af1a6-fef4-414a-a7a6-0a5935c996a8` | asset-management, web3-defi |
| `WEATHER_CHECK_TEMPERATURE` | None | `3f48cd617a2d...` | `b837cbbd-c860-49c8-81f4-71debed4c3fc` | resources-and-agriculture, autonomous-systems |
| `CVE_LOOKUP_CVSS` | None | `6aa11ceb5567...` | `bf3a4be2-5f0e-4386-b2c1-82d3220c5677` | model-economy, science-engineering |
| `SSL_VERIFICATION_CERT` | None | `9ee8991be8a7...` | `2e20f5f0-df10-4058-b61f-453ea15d9bc3` | consumer-automation, model-economy |
| `MALWARE_DETECTION_HASH` | None | `89ed40bd2c6a...` | `5f0b199d-e6ac-458c-b53b-d536fc73fd0c` | model-economy, consumer-platform |
| `URL_SCAN_VERDICT` | None | `f38fd5f03483...` | `8a2d102d-051a-4346-99c6-086910b771a7` | consumer-platform, consumer-automation |
| `THREAT_INTELLIGENCE_INDICATOR` | None | `8170c192c626...` | `d99a2a6d-11c1-486e-9b4b-e71b85fd1720` | conflict-intelligence, exchange |
| `WEATHER_FORECAST_GENERAL` | None | `c7fc9c9936d2...` | `8a9592bb-6942-4070-a067-a51df54c8589` | resources-and-agriculture, autonomous-systems |
| `AIR_QUALITY_INDEX_GENERAL` | None | `d9cb633ab470...` | `d8eea31a-0d31-45fd-b376-4b7d50e446a9` | resources-and-agriculture, healthcare-life-sciences |
| `DNS_RECORD_LOOKUP_GENERAL` | None | `b004ec91b2c4...` | `b8b41b79-fff9-4d8d-870b-eeb6e1e72efd` | consumer-automation, model-economy |
| `TVL_LOOKUP_GENERAL` | None | `84992eb9e785...` | `09a36032-be49-424b-90d5-9c559005f80a` | web3-defi, asset-management |
| `CRYPTO_YIELD_RATE_GENERAL` | None | `a47d4f8bbf6f...` | `42336806-2c92-4342-b297-c8026d35046b` | asset-management, web3-defi |
| `ASSET_RESERVE_ATTESTATION_GENERAL` | None | `9ff0d384b737...` | `abdc1e91-1ffb-465b-a80b-2bc3a89e8351` | stablecoin, asset-management |
| `TOKEN_TOTAL_SUPPLY_VERIFY_GENERAL` | None | `27ca78852680...` | `76a462e7-f1db-49da-8d2d-d1ff7cbdf292` | exchange, web3-defi |
| `GAS_PRICE_GENERAL` | None | `4a18dd7b2562...` | `aefd81dd-de8d-45b4-aa91-3999fe853216` | web3-defi, exchange |
| `MINING_HASHPRICE_VERIFY_GENERAL` | None | `55968a49c0ed...` | `56d38a17-a0eb-4451-8ffb-207960964606` | mining-and-power, commodities |
| `LIQUIDITY_DEPTH_VERIFY_GENERAL` | None | `b1f7a75b2320...` | `848faded-9998-49f7-b642-6c3e5a6819ba` | exchange, institutional-markets |
| `ONCHAIN_METRIC_VERIFY_GENERAL` | None | `55a08de8be7a...` | `90f2f495-84e8-4157-9ad3-4efbb9b0563b` | exchange, web3-defi |
| `MACRO_ECONOMIC_INDICATOR_GENERAL` | None | `8fb3e42135f9...` | `e8d21941-13d3-4cda-ae75-638a760cb515` | institutional-markets, commodities |
| `REGULATORY_FILING_MONITOR_GENERAL` | None | `bf3707a8064a...` | `5c46cc30-06b5-4e0b-92b2-272f982c0ff7` | legal, asset-management |
| `ONCHAIN_TX_LOOKUP_GENERAL` | None | `408b79c97058...` | `06700a90-8b7c-444f-8b84-1fd37b1d7a41` | web3-defi, exchange |
| `FX_NOW_CAD` | None | `9b636dc68923...` | `475e3716-5571-4e0e-a68e-299f18e940a9` | institutional-markets, commodities |
| `FX_NOW_SEK` | None | `c6b2f3bed8d9...` | `0b4199c0-a94c-4e37-b98d-fd22a0c9b708` | institutional-markets, business-commerce |
| `ACADEMIC_SEARCH_GENERAL` | None | `951f1ad765d8...` | `0e69c204-d777-45d9-aa30-4799e1b8f9a2` | science-engineering, healthcare-life-sciences |

## 2. Verified Judgment Preference-Pair Batches (40 Intents, 394 Registered Rows)

| Intent | Verified Rows | Anchor `row_hash` | Hackathon `submission_id` | Missions |
|---|---:|---|---|---|
| `ASSET_RESERVE_ATTESTATION_GENERAL` | 10 | `9e5cad752233...` | `3ba343e4-2ffc-47fc-9a22-7c6d0a11a7c0` | stablecoin, asset-management, mining-and-power |
| `SMART_CONTRACT_AUDIT_GENERAL` | 10 | `0d6670dc599b...` | `97866507-89c3-42a3-a3fb-2452b6f0d33c` | exchange, web3-defi |
| `SECURITY_REVIEW_GENERAL` | 11 | `39013c9dbcef...` | `00bd2bdc-8dbe-4fd7-a70b-34a951e4e9c3` | exchange, model-economy, web3-defi |
| `CODE_PATCH_VERIFY_GENERAL` | 10 | `dd55519505d0...` | `4ada0066-9ff0-4ad3-82be-bfbd3390ab50` | model-economy, science-engineering, autonomous-systems |
| `CODE_REVIEW_GENERAL` | 11 | `21c814ebdb82...` | `887e0ded-14f7-45ca-90e1-7d38e8fd053a` | model-economy, science-engineering |
| `CODE_GENERATION_GENERAL` | 11 | `eb9e973e83be...` | `0ce6a056-83b6-4f58-b851-68348f5aad8f` | personal-agent, model-economy, science-engineering |
| `TASK_EXECUTION_QUALITY_GENERAL` | 11 | `8ad016f7af49...` | `754f0a5f-6c62-452f-b6e4-72a4eb146bdf` | personal-agent, autonomous-systems, science-engineering |
| `CLOUD_RESOURCE_USAGE_GENERAL` | 10 | `d7bd5207ea3e...` | `83b283fb-52bf-4ad8-b2c0-15e7988848e8` | autonomous-systems, mining-and-power |
| `SLA_COMPLIANCE_GENERAL` | 10 | `643ce3f267e1...` | `2ed0799e-1a91-417d-b1e3-dfca60f43bfd` | mining-and-power, consumer-automation, business-commerce |
| `CREDIT_SCORE_VERIFY_GENERAL` | 11 | `4d88cad9a1b3...` | `3ef2e681-4634-4209-8281-e071f295f909` | institutional-markets, business-commerce |
| `INVOICE_LEDGER_RECONCILE_GENERAL` | 9 | `53de7947c5db...` | `baf04146-c8ef-4171-b14c-082871829037` | business-commerce, institutional-markets |
| `CONTRACT_OBLIGATION_AUDIT_GENERAL` | 9 | `09fd1d408043...` | `1d650caa-ae39-47e1-926e-d880b21c9133` | legal, business-commerce |
| `LANGUAGE_TRANSLATION_GENERAL` | 10 | `a5ed19187b33...` | `88946506-4708-48cd-a893-009608c94c34` | consumer-platform, business-commerce |
| `CONTENT_EXTRACTION_GENERAL` | 10 | `4d24ee734601...` | `3483e4c0-3d89-4982-bb6c-4862f9a05d73` | business-commerce, autonomous-systems |
| `CONTENT_MODERATION_GENERAL` | 10 | `a0ea31b25ea3...` | `87fb4184-db18-4824-b437-5d4d347cf4ea` | consumer-platform, legal |
| `AGENT_TASK_GENERAL` | 10 | `a72cfb9cd987...` | `b5976e88-1b74-4c4c-8a9c-67eb51ac9436` | personal-agent, autonomous-systems, model-economy |
| `FRAUD_RISK_GENERAL` | 8 | `b4b54450c94c...` | `36479e54-f437-44ee-97f5-bd5c71e199da` | exchange, stablecoin, business-commerce |
| `LLM_OUTPUT_EVALUATION_GENERAL` | 11 | `198d9648a276...` | `72c6b9dc-5c6f-45b8-8186-b1a336a3b029` | model-economy, science-engineering |
| `EMAIL_SECURITY_GENERAL` | 9 | `11b7a801ad9b...` | `a211b7e7-f9a5-458f-a8ea-234059b3f572` | business-commerce, consumer-platform |
| `SENTIMENT_ANALYSIS_GENERAL` | 11 | `a9dac5dd5a8d...` | `f2c2617c-041a-4293-9606-506037450fc0` | exchange, institutional-markets, consumer-platform |
| `CUSTOMER_TICKET_RESOLUTION_GENERAL` | 11 | `a5e90681097f...` | `905415ef-9c83-4228-b379-0d0b74c7fcb0` | consumer-platform, consumer-automation, business-commerce |
| `FARE_RULE_VERIFY_GENERAL` | 11 | `eba1ac893d77...` | `fa1b6818-79f8-4ae0-84d0-d7c275789b5c` | consumer-platform, consumer-automation |
| `FRAUD_DETECTION_GENERAL` | 7 | `a81c9bd708e5...` | `eda99ba8-30ba-46e0-9902-dabf63bcb7fd` | stablecoin, exchange, business-commerce |
| `TEXT_GENERATION_GENERAL` | 10 | `e5cad42e02fb...` | `bc9f4c8d-ff4b-4d4d-b16b-f3e6db821174` | consumer-platform, personal-agent |
| `CHAT_COMPLETION_GENERAL` | 10 | `9209f27dc6c0...` | `41c9bb41-e4ed-43ff-a649-a8ecc3578a93` | personal-agent, consumer-platform, science-engineering |
| `FACT_CHECK_GENERAL` | 11 | `37a737c8868d...` | `fbc0fcfc-4846-4d9d-9f5c-ff4427318df1` | consumer-platform, science-engineering, healthcare-life-sciences |
| `TEXT_CLASSIFICATION_GENERAL` | 10 | `2f9ae6e1b6d9...` | `87b0669a-5156-49f8-829c-e4edd57046ac` | consumer-platform, business-commerce |
| `VULNERABILITY_TRIAGE_GENERAL` | 10 | `2bff606413c0...` | `e2d9ce24-236f-44ce-9a85-615a5e65e6ee` | model-economy, web3-defi, exchange |
| `TRANSACTION_RISK_GENERAL` | 6 | `0bad76bdf40f...` | `42f99963-350d-4580-98f5-8126f8930e45` | stablecoin, mining-and-power, exchange |
| `TASK_COMPLETION_GENERAL` | 8 | `b1c18092e879...` | `8375269f-ed67-4b88-8e91-cbd9f8b6d11e` | autonomous-systems, personal-agent, consumer-automation |
| `TEXT_AUTHENTICITY_CHECK_GENERAL` | 6 | `96e18d428d6d...` | `fbd2001a-7c09-47bf-98bf-f6ca643a06f6` | conflict-intelligence, legal, consumer-platform |
| `KEYWORD_EXTRACTION_GENERAL` | 11 | `3beb7e792809...` | `2cdb9f1b-158d-464d-baed-d67facc2c23b` | healthcare-life-sciences, science-engineering, business-commerce |
| `RESEARCH_SYNTHESIS_GENERAL` | 11 | `c1f5f3039c4c...` | `09e11e34-1335-4493-b27a-9b1b56112bcd` | healthcare-life-sciences, science-engineering |
| `PLAGIARISM_DETECTION_GENERAL` | 12 | `127791395aa0...` | `6e8f7c33-a95a-483e-8cf4-fa907ed702e7` | legal, consumer-platform, science-engineering |
| `TEXT_SUMMARIZATION_GENERAL` | 12 | `df6d7c08d55f...` | `e1f70213-f39b-4ea0-a20f-9499ff5ee8b6` | healthcare-life-sciences, science-engineering, legal |
| `GRAMMAR_SPELL_CHECK_GENERAL` | 7 | `a28a1335330d...` | `c4a4f6ed-27ab-4b11-adff-a9494519d29a` | personal-agent, consumer-platform, business-commerce |
| `ENTITY_EXTRACTION_GENERAL` | 6 | `cb43f67f7c74...` | `bf010d5d-c6b2-461a-a149-b3cf097a4f05` | healthcare-life-sciences, conflict-intelligence, asset-management |
| `CHATBOT_CONVERSATION_GENERAL` | 9 | `2e7ce249fcf0...` | `45b3bcd5-d70c-4cdb-a702-22e987ea6769` | personal-agent, consumer-platform, model-economy |
| `SEMANTIC_SIMILARITY_GENERAL` | 12 | `b239c5febe2a...` | `212fd53c-d17f-49cd-92f8-4dc531e5e79a` | model-economy, science-engineering |
| `QUESTION_ANSWERING_GENERAL` | 12 | `d8bc0b4967a0...` | `b7ed0cb5-abd1-447b-8ac2-1f48796d7e78` | healthcare-life-sciences, science-engineering, personal-agent |
