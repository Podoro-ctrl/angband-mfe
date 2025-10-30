### **A. Startup & Data Loading**

#### Valid path loads data  
**Description:** Load a valid monsters file; expect monster objects created.  
**Actual Output Observed:** Loader returned 2 monsters (`Cave troll`, `Ancient dragon`) from a sample file; fields populated (name, base, speed, hp, exp, blows, flags, flags-off, desc).  
**Final Status:** PASS

#### Invalid path rejected  
**Description:** Load from a non-existent path.  
**Actual Output Observed:** `FileNotFoundError` raised immediately; no partial state.  
**Final Status:** PASS

#### Empty dataset  
**Description:** Valid file with no monsters.  
**Actual Output Observed:** Loader returned `[]`; no crash.  
**Final Status:** PASS

### **B. Step 1 — Picking a Monster (Screens 1 & 2)**

#### Category list displays bases  
**Description:** Show Screen 1 and list bases.  
**Actual Output Observed:** Printed welcome banner and base names; function returned list with ≥ 2 bases for sample data.  
**Final Status:** PASS

#### Select category → shows monsters for that base  
**Description:** Given a base, Screen 2 lists its monsters.  
**Actual Output Observed:** Printed “Please select a specific monster to edit.” and the monsters belonging to the chosen base.  
**Final Status:** PASS

#### Invalid category choice  
**Description:** Enter invalid choice then valid; should re-prompt and return the valid choice.  
**Actual Output Observed:** Printed validation message on the first (invalid) input, re-prompted, accepted the second (valid) input, and **returned the selected base**.  
**Final Status:** PASS

#### Invalid basic type choice  
**Description:** Enter invalid monster then valid; should re-prompt and return valid selection.  
**Actual Output Observed:** Printed validation message on the first (invalid) input, re-prompted, accepted the second (valid) input, and **returned the selected monster**.  
**Final Status:** PASS

### **C. Step 2 — Viewing & Editing Monster (Screens 3 & 4)**

#### Display monster info  
**Description:** Screen 3 prints all fields and returns editable fields.  
**Actual Output Observed:** Output included name, speed, hit_points, exp, blows, flags, flags_off, etc.; returned editable list included core and extra fields.  
**Final Status:** PASS

#### Edit name (string)  
**Description:** Update name with a non-empty string.  
**Actual Output Observed:** Name changed from “Old Name” → “New Name”; confirmation printed.  
**Final Status:** PASS

#### Edit speed (uint) happy-path  
**Description:** Enter `110`.  
**Actual Output Observed:** Parsed as integer; stored; confirmation printed.  
**Final Status:** PASS

#### Edit hit-points (uint/string)  
**Description:** Set hp to `"3d5"`.  
**Actual Output Observed:** `hit_points` updated; confirmation printed.  
**Final Status:** PASS

#### Edit experience (uint)  
**Description:** Set exp to `1200`.  
**Actual Output Observed:** Value updated; confirmation printed.  
**Final Status:** PASS

#### Edit description (string, multi-line)  
**Description:** Provide `Line1\nLine2`.  
**Actual Output Observed:** Description stored with literal `\n`; confirmation printed.  
**Final Status:** PASS

#### Edit flags (List<string>) add  
**Description:** Add `UNIQUE, unique, EVIL`; expect dedupe/normalization.  
**Actual Output Observed:** Stored as `{"UNIQUE", "EVIL"}` (uppercased, deduped).  
**Final Status:** PASS

#### Add a Blow (method/effect/dice)  
**Description:** Add `CLAW:HURT:2d4, BITE:POISON:1d6`.  
**Actual Output Observed:** Two Blow entries appended with correct fields.  
**Final Status:** PASS

#### Cancel edit and return  
**Description:** Choose `done` to exit Screen 4.  
**Actual Output Observed:** Printed “Exiting edit mode for this monster.” and returned to prior flow.  
**Final Status:** PASS

#### Monster.editField() type safety (proxy via update_field)  
**Description:** Supply non-integer `"fast"` for an integer field (speed).  
**Actual Output Observed:** Printed “Invalid integer; no change made.” Field unchanged.  
**Final Status:** PASS

### **D. Step 3 — Continue or Save? (Screen 5)**

#### Success message before save  
**Description:** After an edit, message should say changes are staged; present options.  
**Actual Output Observed:** Printed “Edits are in memory, not saved yet.” and listed `edit/save/quit` choices; returned the chosen value.  
**Final Status:** PASS

#### Choose Edit Another  
**Description:** Select `edit`.  
**Actual Output Observed:** Function returned `"edit"`.  
**Final Status:** PASS

#### Choose Save  
**Description:** Select `save`.  
**Actual Output Observed:** Function returned `"save"`.  
**Final Status:** PASS

### **E. Step 4 — Writing Out the New File (Screens 6 & 7)**

#### Valid save path (first try)  
**Description:** Provide a valid, writable path.  
**Actual Output Observed:** File written with `name`, `base`, etc.; success message printed; function returned `True`.  
**Final Status:** PASS

#### Invalid filename → Screen 7 loop  
**Description:** First enter invalid path, then valid.  
**Actual Output Observed:** Printed “Can’t write there. Please enter a valid file name.”; on retry with valid path, saved successfully and returned `True`.  
**Final Status:** PASS

#### Unwritable destination (permissions)  
**Description:** Simulate permission failure so it stays on Screen 7 until cancel.  
**Actual Output Observed:** Printed path-invalid message repeatedly; on `cancel` returned `False`.  
**Final Status:** PASS

#### Disk full / I/O error  
**Description:** Simulate a write error after validation.  
**Actual Output Observed:** Printed `Write error: <...>` with guidance; returned to prompt; on `cancel` returned `False`.  
**Final Status:** PASS

#### Cancel on save prompt  
**Description:** Choose `cancel` immediately.  
**Actual Output Observed:** Function returned `False` (no file written).  
**Final Status:** PASS

### **I. Usability & Messaging**

#### Field-specific help on Screen 4  
**Description:** When editing `blows`, show type/format guidance.  
**Actual Output Observed:** Printed “Enter blows as comma-separated method:effect:dice entries.” and example lines.  
**Final Status:** PASS
