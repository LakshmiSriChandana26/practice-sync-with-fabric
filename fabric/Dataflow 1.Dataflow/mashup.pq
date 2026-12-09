[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "Query_DataDestination", IsNewTarget = true], Settings = [Kind = "Automatic", TypeSettings = [Kind = "Table"]]]}]
shared Query = let
  Source = SharePoint.Files("https://cognine1-my.sharepoint.com/personal/chandana_lakshmipuram_cognine_com", [ApiVersion = 15]),
  #"Filtered rows" = Table.SelectRows(Source, each ([Extension] = ".csv") and ([Name] = "encounters.csv"))
in
  #"Filtered rows";
shared Query_DataDestination = let
  Pattern = Lakehouse.Contents([HierarchicalNavigation = true, EnableVorder = true, OutputMetadataRefresh = true, CreateNavigationProperties = false, EnableFolding = false]),
  Navigation_1 = Pattern{[workspaceId = "6dc749f1-3931-49f8-924e-5ea271d1d0fa"]}[Data],
  Navigation_2 = Navigation_1{[lakehouseId = "9e23fc51-9639-4380-a4e8-8b360c6e234f"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "encounters", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
