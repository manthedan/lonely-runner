module

import Lean

/-! Compare the declarations actually elaborated by Lean, independently
of the export-based theorem comparator. Optionally emit extended roots. -/
open Lean

private def visible (n : Name) : Bool :=
  !n.isInternal && !isPrivateName n && !n.hasMacroScopes

-- Compare the raw expressions including binder names, binder kinds and metadata.
private def same (a b : Expr) := a.equal b

private def check (ref sol : ConstantInfo) (target : Bool) : IO Unit := do
  unless ref.levelParams == sol.levelParams && same ref.type sol.type do
    throw <| IO.userError s!"different universes or type for {ref.name}"
  match ref, sol with
  | .thmInfo t, .thmInfo _ =>
    unless target do throw <| IO.userError s!"unlisted theorem {t.name}"
    IO.println s!"theorem {t.name}"
  | .defnInfo d, .defnInfo e =>
    if target || d.safety != e.safety || !same d.value e.value then
      throw <| IO.userError s!"different body or mislisted definition {d.name}"
    IO.println s!"definition {d.name}"
  | _, _ => throw <| IO.userError s!"unexpected declaration kind for {ref.name}"

public def main (args : List String) : IO Unit := do
  initSearchPath (← findSysroot)
  let cfg ← IO.ofExcept (Json.parse (← IO.FS.readFile "comparator.json"))
  let exports ← IO.ofExcept (cfg.getObjValAs? (Array String) "theorem_names")
  let names := exports.map String.toName
  let ref ← importModules #[{module := `Challenge}] {}
  let sol ← importModules #[{module := `Solution}] {}
  if sol.header.moduleNames.contains `Challenge then
    throw <| IO.userError "challenge imported by solution"
  let some idx := ref.header.moduleNames.idxOf? `Challenge
    | throw <| IO.userError "missing challenge module"
  let decls := ref.header.moduleData[idx]!.constants.filter fun c => visible c.name
  for c in decls do
    let some proof := sol.find? c.name
      | throw <| IO.userError s!"missing {c.name}"
    check c proof (names.contains c.name)
  let mut roots := #[]
  for (mod, i) in sol.header.moduleNames.zipIdx do
    if mod == `Solution || (`GroupCubes).isPrefixOf mod then
      for c in sol.header.moduleData[i]!.constants do
        if !visible c.name then continue
        if mod == `Solution && !names.contains c.name then
          throw <| IO.userError s!"unexpected solution export {c.name}"
        if c.isTheorem && (`GroupCubes).isPrefixOf c.name then
          roots := roots.push c.name.toString
  for n in names do
    unless decls.any (fun c => c.name == n && c.isTheorem) && roots.contains n.toString do
      throw <| IO.userError s!"missing theorem {n}"
  if let [file] := args then
    IO.FS.writeFile file (String.intercalate "\n" roots.toList)
