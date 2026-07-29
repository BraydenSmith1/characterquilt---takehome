# notes
- there are 2 problems in the customer_report: two acme campaigns (instead of 1) and an unfinished run
- there are 6 entries in the target_accounts file. only five were requested. 2 of them are acme accounts and share the same id
- only one acount has saved_brand_kit_id and saved_template_id
- 

# what went wrong
- the customer requested a product for 5 different companies. target_accounts.json identifies 6 accounts. there is an acme duplicate.
- the customer states that one of the two kits is not Northstar. that is because the duplicate acme account already has a brand kit saved on file which is the default kit.
- the _make_deliverables function in repair_lab.py gives preference to saved_brand_kit_id/saved_template_id if present
- there are no precautions for duplicates in any of the functions

- also, the reason the customer may have been unable to finish the run is because of an error in failure-traces.jsonl

# what "complete" should mean
- "complete" is practically hardcoded right now. it currently defines "complete" against what the function produced as opposed to what the customer asked for
- "complete" should confirm that the customer recieved the correct product for the correct companies as requested. in this instance, that would be 3 linkedin ads and one landing page for the 5 requested companies

# what i will change
- i will change the functions that allow duplicates to slip through and inaccurately say "complete"
- i will also change the repeating loop in failure-traces 

# why the fix holds
- i altered the functions in repair_lab.py to now group by company_id instead of source_row_id
- i added an error in build_capaign_plan so that the bug in trace-retry fails instead of looping indefinetly

# what i left alone
- i am tempted to get rid of any saved_ids all together, but decided that was outside the scope of this complaint