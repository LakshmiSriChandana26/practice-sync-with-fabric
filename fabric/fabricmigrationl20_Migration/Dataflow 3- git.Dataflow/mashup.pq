[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "departments_api_snapshot_DataDestination", IsNewTarget = true], Settings = [Kind = "Automatic", TypeSettings = [Kind = "Table"]]]}]
shared departments_api_snapshot = let
  Source = Json.Document(Web.Contents("https://raw.githubusercontent.com/LakshmiSriChandana26/HealthcareData/main/departments_api_snapshot.json")),
  #"Converted to table" = Table.FromRecords({Source}),
  #"Expanded data" = Table.ExpandListColumn(#"Converted to table", "data"),
  #"Expanded data1" = Table.ExpandRecordColumn(#"Expanded data", "data", {"department_id", "department_name", "organization_id", "cost_center"}, {"data.department_id", "data.department_name", "data.organization_id", "data.cost_center"}),
  #"Changed column type" = Table.TransformColumnTypes(#"Expanded data1", {{"source", type text}, {"endpoint", type text}, {"extracted_at_utc", type datetime}, {"count", Int64.Type}, {"data.department_id", type text}, {"data.department_name", type text}, {"data.organization_id", type text}, {"data.cost_center", type text}})
in
  #"Changed column type";
shared departments_api_snapshot_DataDestination = let
  Pattern = Lakehouse.Contents([HierarchicalNavigation = true, EnableVorder = true, OutputMetadataRefresh = true, CreateNavigationProperties = false, EnableFolding = false]),
  Navigation_1 = Pattern{[workspaceId = "6dc749f1-3931-49f8-924e-5ea271d1d0fa"]}[Data],
  Navigation_2 = Navigation_1{[lakehouseId = "9e23fc51-9639-4380-a4e8-8b360c6e234f"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "departments_api_snapshot", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
