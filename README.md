# TAPython

Build Unreal Editor tools with Python and preview changes to native Slate interfaces live in the editor.

[Install](#how-to-install) · [Quick Start](#quick-start) · [Overview](#overview) · [Website](https://www.tacolor.xyz/pages/TAPython.html) · [Documentation](https://www.tacolor.xyz/tapython/welcome_to_tapython.html)

## What's New

### v1.4.4

Support UE 5.9.0 on Win64.

### v1.4.3

- Use `project_name` in the health check response to tell which project is open when running multiple editors.
- Fixed a crash during Python garbage collection in later v1.4.3 builds.

### v1.4.2

#### Status bar

**Minimal Service** adds a button to the Level Editor status bar. Hover over it to see the service state, heartbeat count, and uptime. The heartbeat updates once per second while the service is running.

![Minimal Service in the Level Editor status bar](Images/154_status_bar.png)

1. Copy the [StatusBarExample folder](Examples/StatusBarExample) into your project's `TA/TAPython/Python/` folder.
2. Open the editor. TAPython scans its Python content folder and subfolders for JSON files with a top-level `StatusBar` block. It discovers `StatusBarExample/MinimalStatusBar.json` and starts the enabled service. If the editor is already open, run `TAPython.RefreshStatusBar` in the Unreal console to scan again.
3. Click **Minimal Service** and choose **Show Service Info** to display the current state. Choose **Toggle Service** to stop it. The icon turns gray and the heartbeat stops. Choose it again to restart the service.

The JSON sets the button text with `Label` and calls `tick()` every second with `TickPyCmd`. The Python code uses the service's `Aka` (`MinimalStatusBar`) to update the tooltip and toggle the running state. [JSON configuration](Examples/StatusBarExample/MinimalStatusBar.json) · [Python implementation](Examples/StatusBarExample/MinimalStatusBar.py)

#### Fixes

- Fixed an editor error when reloading a Chameleon Tool.
- Fixed a menu entry disappearing when it had the same name as a submenu.

### v1.4.1

#### PythonBPLib

- Add `save_viewport_actor_id_mask` to save a mask with a different color for each actor.
- Add `save_viewport_depth_map` to save a depth map using a fixed or automatic depth range.
- Show or hide the active viewport toolbar and toggle editor overlays across all viewports.
- Fixed viewport size returning zero in Sequencer.

#### PythonMaterialLib

- Add `get_material_compile_diagnostics` to find which nodes caused a material to fail compilation.
- Create, edit, and remove comment boxes in a material graph from Python.
- Export material functions in the same JSON format as materials.

#### Chameleon Tools

- Add `OnPostInit` to run Python after a tool initializes.
- Show a service's running state in the editor status bar and run Python from its menu. See the [status bar example](#status-bar).
- Add text getter and setter support for `SSearchBox`, `SRichTextBlock`, and `SHyperlink`.

#### Fixes

- Fixed a command-line cooking failure.

### v1.4.0b

#### Python coroutines

Run a Python task over several editor frames. A coroutine can wait for frames or seconds, then resume on the editor's main thread. You can cancel a running task or get its result when it finishes.

#### Fixes

- Fixed file, folder, and asset path dialogs returning the previous selection after cancellation.
- Fixed screenshots with Slate overlays on UE 5.8 and a compile error on UE 5.6.

[Download v1.4.0b for UE 5.6.1, 5.7.4, or 5.8.0 (Win64)](https://github.com/cgerchenhp/UE_TAPython_Plugin_Release/releases/tag/v1.4.0b-ue5.8.0).

### v1.3.3

Supports Unreal Engine 5.8.

#### PythonBPLib - Viewport Stats & Overlay Screenshot

| Function Name                          | Description                                                                                |
| -------------------------------------- | ------------------------------------------------------------------------------------------ |
| `get_active_viewport_stat_texts`       | Get stat text values currently shown on the active viewport (FPS, Frame, Game, Draw, etc.) |
| `get_latest_stat_names`                | Get all stat names present in the latest game-thread stats data                            |
| `get_latest_stat_data`                 | Get one stat's latest values by name                                                       |
| `get_active_viewport_slate_rect`       | Get the active viewport's inner Slate rect in desktop coordinates                          |
| `save_editor_screenshot_with_overlays` | Capture the editor backbuffer as PNG, including stat text and Slate UI overlays            |

#### PythonBPLib - World & Actor Queries

| Function Name               | Description                                                                  |
| --------------------------- | ---------------------------------------------------------------------------- |
| `get_world_type`            | Get the world type for an object (returns `ETypedElementWorldType` + string) |
| `get_world`                 | Get the current active world, auto-detecting Editor / PIE / Simulate mode    |
| `get_selected_level_actors` | Get selected level actors in both Editor and PIE mode                        |
| `get_all_level_actors`      | Get all level actors in the specified world (supports Editor and PIE mode)   |

#### Fixes

- Fixed inaccurate stat unit data returned by `get_active_viewport_stat_texts`
- Fixed `get_world` deprecation warning (renamed to `get_active_world` internally)

---

### v1.3.2

#### PythonBPLib - LLM / Agent-Friendly APIs

New functions designed for LLM-agent workflows and editor automation:

| Function Name                 | Description                                                                                         |
| ----------------------------- | --------------------------------------------------------------------------------------------------- |
| `get_opened_window`           | Get currently opened editor windows                                                                 |
| `get_opened_assets`           | Get assets currently opened in editor tabs                                                          |
| `get_modified_properties`     | Get an object's properties that differ from CDO; supports `bIncludeComponents` for Actor components |
| `get_cdo_properties`          | Get an object class's CDO default property values                                                   |
| `get_foreground_tab`          | Get the currently focused docked tab (label + tab_id)                                               |
| `get_object_referencers`      | Get all objects that reference the given UObject                                                    |
| `get_current_level_blueprint` | Get the Level Blueprint of the current persistent level                                             |

#### PythonMaterialLib - Material & Function Inspection

| Function Name                                 | Description                                                          |
| --------------------------------------------- | -------------------------------------------------------------------- |
| `get_mat_logic`                               | Get material node connections as a formatted string (LLM-friendly)   |
| `get_mat_logic_with_node_ids`                 | Get material logic including internal node IDs                       |
| `get_mat_parameters`                          | Get all material parameters as a formatted string                    |
| `get_mf_logic`                                | Get MaterialFunction node logic as a formatted string                |
| `get_mf_parameters`                           | Get all MaterialFunction parameters as a formatted string            |
| `get_double_vector_parameter_values`          | Get DoubleVector parameter values of a material or material instance |
| `set_double_vector_parameter_value`           | Set a DoubleVector parameter value on a MaterialInstanceConstant     |
| `get_material_parameter_collection_usage`     | Get all MPC parameter references used in a material                  |
| `get_static_component_mask_parameter_values`  | Get StaticComponentMask parameter values                             |
| `set_static_component_mask_parameter_value`   | Set a StaticComponentMask parameter on a MaterialInstanceConstant    |
| `set_static_component_mask_parameters_values` | Batch-set multiple StaticComponentMask parameters                    |

#### PythonBPLib - Viewport Capture & Screenshot

| Function Name               | Description                                                                              |
| --------------------------- | ---------------------------------------------------------------------------------------- |
| `save_viewport_as_png`      | Save the active viewport content as PNG (faster than `get_viewport_pixels_as_data`)      |
| `start_viewport_capture`    | Start a C++-ticker-driven viewport recording session (buffered, written to disk on stop) |
| `stop_viewport_capture`     | Stop capture and flush buffered frames to disk (background thread)                       |
| `cancel_viewport_capture`   | Cancel capture and discard buffered frames without writing to disk                       |
| `get_viewport_capture_info` | Get current capture status: phase, captured_frames, written_frames, max_frames           |

#### PythonBPLib - Other Additions

| Function Name                         | Description                                                                      |
| ------------------------------------- | -------------------------------------------------------------------------------- |
| `get_component_bounds`                | Get world-space bounds (Origin, BoxExtent, SphereRadius) of a PrimitiveComponent |
| `get_selected_actors`                 | Get selected actors, works in both Editor and PIE mode                           |
| `request_viewport_focus_on_selection` | Focus viewport on selection without animation                                    |

#### Console Command

- Added `tapython_exec` — a console command that executes a Python expression in the Unreal main thread and returns the result as a string. Useful for LLM agent tool-call integration.

#### Rename: SlateLib → WidgetLib

`PythonSlateLib` has been renamed to `PythonWidgetLib`. Existing Python code using `unreal.PythonSlateLib` should be updated to `unreal.PythonWidgetLib`.

#### Fixes

- Fixed crash when taking large-size screenshot previews
- Fixed errors when adding adjacent landscape tiles
- Fixed landscape height get/set issues
- Fixed focus position calculation for `request_viewport_focus_on_selection`
- Fixed various crash issues

---

### v1.3.1

#### Editor Mode - Hover Event

Added `EditorModeOnHover` event callback in Editor Mode JSON. This is triggered as the user moves the mouse over the viewport without pressing any button (preview before clicking), enabling brush-range previews and similar interaction hints.

```json
{
  "EditorModeOnHover": "$this_tool.on_hover(%input_ray)"
}
```

#### Editor Mode - Cursor Control

| Function Name                  | Description                                                                                            |
| ------------------------------ | ------------------------------------------------------------------------------------------------------ |
| `set_editor_mode_cursor`       | Set the cursor type for the active Editor Mode tool by name (e.g., `"Crosshairs"`, `"Hand"`, `"None"`) |
| `get_editor_mode_cursor`       | Get the current cursor type name of the active Editor Mode tool                                        |
| `set_editor_mode_cursor_by_id` | Set cursor by integer enum value (see `EMouseCursor::Type`)                                            |
| `get_editor_mode_cursor_id`    | Get the current cursor type as integer                                                                 |

#### ChameleonData

- Add `set_style` — change the style of a widget at runtime by specifying a StyleSet name and property name. Supports a subset of Slate widget types.

#### Slate

- `SImage`, `set_image_from_path`, `set_image_from` now support **SVG** files in addition to raster image formats.

#### PythonTextureLib

| Function Name                     | Description                                                                 |
| --------------------------------- | --------------------------------------------------------------------------- |
| `set_texture2d_content`           | Write pixel data to a Texture2D mip level from a memory address             |
| `set_texture2d_rhi`               | Directly update Texture2D GPU resource via RHI (faster for runtime drawing) |
| `set_texture_render_target2d_rhi` | Directly update RenderTarget2D GPU resource via RHI (faster for animation)  |

#### Fixes

- Fixed `SComboBox` crash on initialization
- Path mismatch in resource loading now emits a Warning instead of a hard error

### v1.3.0

#### Editor Mode Support

Starting from TAPython v1.3.0, you can create custom **Editor Modes** using **JSON for UI definition + Python for logic**, without writing any C++ code, with support for live hot-reloading.

![Editor Mode Menu](Images/144_editor_mode_menu.png)

**Editor Mode** is a specialized editing tool framework that allows developers to create independent interactive environments for specific editing tasks, similar to Unreal Engine's Landscape Editing Mode, Foliage Painting Mode, etc.

##### Key Features

- **Independent Interaction Logic**: Capture and handle mouse, keyboard, and other input events
- **Custom User Interface**: Create specialized UI layouts in both main panel and viewport overlay
- **Viewport Interaction**: Support for painting, sculpting, placement operations with mouse drag
- **PropertySet Support**: Define tool properties that automatically display in the UI panel
- **Rich Callback Events**: Mouse down/up, drag, wheel, and capture control events
- **No C++ Required**: Develop entirely with Python + JSON configuration

##### Minimal Example

A simple Editor Mode that displays screen coordinates when the mouse is dragged:

![Minimal Editor Mode](Images/146_minimal_editor_mode.png)

```json
{
  "EditorModeName": "Minimal Editor Mode",
  "InitPyCmd": "import EditorModeExample; EditorModeExample.MinimalEditorMode(%JsonPath)",
  "Aliases": {
    "$this_tool": "EditorModeExample.MinimalEditorMode.MinimalEditorMode()"
  },
  "EditorModeOnDrag": "$this_tool.on_drag(%input_ray, %mouse_button, %delta_time)",
  "Root": { "SBorder": { ... } }
}
```

![Running Effect](Images/G047_editor_mode_minimal.webp)

##### Advanced Features

**Menu System:**

![Menu Structure](Images/152_menu_titles.png)

- Tool-specific menu (configurable via OnTabContextMenu)
- Available Tools menu (auto-discovery of all Editor Modes)
- Viewport menu (control UI visibility and interaction)

**Viewport UI:**

![Viewport UI](Images/147_viewport_ui.png)

In addition to the main panel, you can overlay UI controls directly on the viewport for brushes, information display, and interactive controls.

**Callback Events:**

| Event Name               | Trigger Time                | Parameters                                   |
| ------------------------ | --------------------------- | -------------------------------------------- |
| `EditorModeOnMouseDown`  | Mouse button pressed        | `%input_ray`, `%mouse_button`, `%delta_time` |
| `EditorModeOnMouseUp`    | Mouse button released       | `%input_ray`, `%mouse_button`, `%delta_time` |
| `EditorModeOnDrag`       | During mouse drag           | `%input_ray`, `%mouse_button`, `%delta_time` |
| `EditorModeOnDragEnd`    | Drag ends                   | `%input_ray`, `%mouse_button`, `%delta_time` |
| `EditorModeOnMouseWheel` | Mouse wheel                 | `%wheel_delta`                               |
| `EditorModeCanCapture`   | Determine if input captured | `%input_ray`, `%mouse_button`                |

For more details and complete examples, see: [How to Create Editor Modes with TAPython](https://www.tacolor.xyz/Howto/create_editor_modes_with_tapython.html)

![Advanced Example](Images/G048_editor_mode.webp)

##### New Python APIs (v1.3.0)

**ChameleonData - Editor Mode APIs:**

| Function Name                           | Description                               |
| --------------------------------------- | ----------------------------------------- |
| `get_chameleon_editor_mode_json_path`   | Get JSON file path of current Editor Mode |
| `get_editor_mode_event_command`         | Get Python command for specified event    |
| `get_editor_mode_property_set`          | Get PropertySet instance of current tool  |
| `is_chameleon_editor_mode_enabled`      | Check if Editor Mode is enabled           |
| `log_chameleon_editor_mode`             | Output current Editor Mode state to log   |
| `set_chameleon_editor_mode_enabled`     | Enable/disable Editor Mode                |
| `get_editor_mode_capture_middle_button` | Get whether middle button is captured     |
| `get_editor_mode_capture_right_button`  | Get whether right button is captured      |
| `set_editor_mode_capture_middle_button` | Set whether to capture middle button      |
| `set_editor_mode_capture_right_button`  | Set whether to capture right button       |
| `get_chameleon_editor_mode`             | Get Editor Mode instance                  |

**ChameleonData - SCanvas Element Operations:**

| Function Name                          | Description                      |
| -------------------------------------- | -------------------------------- |
| `set_canvas_element_position`          | Set viewport UI element position |
| `get_canvas_element_position`          | Get viewport UI element position |
| `set_canvas_element_size`              | Set viewport UI element size     |
| `get_canvas_element_size`              | Get viewport UI element size     |
| `set_canvas_element_position_by_index` | Set UI element position by index |
| `get_canvas_element_position_by_index` | Get UI element position by index |
| `set_canvas_element_size_by_index`     | Set UI element size by index     |
| `get_canvas_element_size_by_index`     | Get UI element size by index     |

**ChameleonData - Project Settings:**

| Function Name                 | Description                 |
| ----------------------------- | --------------------------- |
| `get_python_project_settings` | Get Python project settings |
| `get_python_additional_paths` | Get Python additional paths |

### v1.2.7

Support UE 5.7.0 Preview

### v1.2.6

Support UE 5.6.1

#### Fixes

- fix "OnControlRigEditorMenu" not working in ControlRigEditor

### v1.2.5

Support UE 5.6.0

#### Fixes

- fix Utilities.Utils.py get_attr error on read-only properties
- fix Sketch json file not following the PythonContentFolder directory setting issue
- remove some useless Log output

#### Optimization

- "MenuEntries" feature skips files starting with "." when searching for json files to avoid interference from files like .mypy_cache

#### DefaultResource

- Remove AsyncTaskExample
- DisUnreal skips redundant writes to unchanged files

### v1.2.4

Support UE 5.5.4

#### PythonBPLib

- Add `get_module_names` to retrieve module names and their corresponding DLL paths.
- Add `get_editor_mode_names` to retrieve editor mode names.
- Add `get_editor_mode_ids` to retrieve editor mode identifiers.
- Add `change_editor_mode` for switching the active editor mode.
- Add `flip_y` parameter to `set_render_target_data`.

#### Fixes

- Fixed the issue where `Alias` had not taken effect in callback commands for the following controls:
  `SSlider`, `SComboButton`, `SEditableText`, `SEditableTextBox`,
  `SMultiLineEditableText`, `SMultiLineEditableTextBox`, `SListView`, `STreeView`.

### v1.2.3

Support UE 5.5.0

#### Slate

- Add Support for `SCircularThrobber`
- Add Support for `SProperty`

#### PythonLevelLib

- Add `apply_world_offset` for applying world offset
- Add `delete_umap` for deleting UMap

#### PythonLandscapeLib

- Add `get_weightmap_data` for getting the weight map used by the specified layer of the terrain
- Add `get_weightmap_data` for getting the weight map used by the specified layer of the terrain
- Add `set_weightmap_data` for setting the weight map used by the specified layer of the terrain
- Add `get_layer_names` for getting the names of the layers used by the terrain
- Add `clear_layer` for clearing the specified layer of the terrain
- Add `clear_all_layers` for clearing all layers of the terrain
- Add `get_visibility_data` for getting the visibility data of the specified layer of the terrain
- Add `assign_layer_info` for specifying the layer information of the terrain
- Add `recalculate_normals` for recalculating the normals of the terrain
- Add `get_used_paint_layers` for getting the names of the layers already used by the terrain

#### AliasNames

Add `Aliases` field in the `json` file to set aliases. For example, in the following settings, you can use `$this_tool` in the settings to replace `PCG_Bridge.PCG_Bridge.PCG_Bridge()` later, and you can use `$this_tool` in the Json file settings to replace the content after it.

```json
    "Aliases": {
        "$this_tool": "PCG_Bridge.PCG_Bridge.PCG_Bridge()"
    },
```

#### Improvement

- Cache Json files to improve parsing speed

#### Fix

- Fixed the issue of `BorderBackgroundColor` not being set for `SExpandableArea`

#### Experimental

##### DetailPanelCustomization

###### Settings

Add the following settings to control the behavior of `DetailPanelCustomization`.

```ini
[DetailPanelCustomization]
IsDetailCustomizationEnabled=True
IsForceAddDetailCustomization=False
IsReusingWidget=False
ClassName=SomeClassA
ClassName=SomeClassB
```

- IsDetailCustomizationEnabled
  Whether to enable `DetailPanelCustomization`
- IsForceAddDetailCustomization
  Whether to override its Customization for UClass that has already been added Customization in C++
- IsReusingWidget
  Reuse Widget or not
- ClassName
  ArrayCollection of UClass types that enable `DetailPanelCustomization`, which need to be set in the config first, and then set their specific content in the editor

##### ChameleonData

- Add `add_detail_customization` to add `DetailPanelCustomization` to the specified object
- Add `clear_detail_customization` to clear `DetailPanelCustomization`
- Add `get_customized_object` to get the CustomizationPanel of the specified object through UniqueID
- Add `log_all_saved_detail_customization` to print all saved Customization
- Add `get_detail_panel_customized_class_names` to get all UClass that have been added Customization

#### PythonBPLib

- Add `GetUniqueID` to get the UniqueID of the specified object

### v1.2.2

Support UE5.4.1

#### Note for UE5.4

**Unreal Engine 5.4 uses Python 3.11.8, so we need to install the third-party library of Python 3.11.8.**

If you are using the default resources provided by the old TAPython, some of the code in the old ObjectDetailViewer is incompatible with 3.11.8. You can find the corresponding file in the DefaultResources of TAPython v1.2.2 and replace the original file. Or you can also find the corresponding file [here](https://github.com/cgerchenhp/TAPython_DefaultResources)

##### PythonTextureLib

- GetTexture2DContent Get Specified Mip Level Content of Texture2D

##### Menus

The menu items created through the "MenuEntries" field will be automatically sorted

##### Fix

- fix `SOverlay` field 'unhandled' message
- fix some warning message output incorrect value

#### Experimental

Below is Experimental. It is only recorded here. There may be major changes later, and it is not recommended to use it in official tools.

Add the ability to modify the content of TextureArray (Experimental)

- GetTexture2DArrayContent Get Specified Slice Content of Texture2DArray
- SetTexture2DArraySlice Set Specified Slice Content of Texture2DArray
- SetImageDataFromMemory Set Specified Slice Content of Texture2DArray
- SetTexture2DArrayDataAt Set Specified Slice Local Content of Texture2DArray
- GetPixelAtTexture2DArray Get Specified Slice Local Content of Texture2DArray

### v1.2.1

#### New Features

##### Define menu entry directly in Chameleon Tool's Json file

Add `Define menu entry directly in Chameleon Tool's Json file` feature. (In contrast, previous versions required defining menu entries in `MenuConfig.json`)

This feature is similar to the way Unity's MenuItem works, eliminating the need to define menu entries in `MenuConfig.json`. It is undoubtedly a great help for the migration and merging of tools.

###### How to use

Add menu entries for the tool through the `MenuEntries` field in the ChameleonTools json file. For example, in the following example, a menu entry `Tools/Image Compare` is defined for "Chameleon Tool". Clicking this menu entry will open the `Image Compare` tool.

![138_ChameleonAutoMenu](Images/138_ChameleonAutoMenu.png)

```json
{
  "TabLabel": "Image Compare",
  "InitTabSize": [1000, 650],
  "InitTabPosition": [200, 100],
  "MenuEntries": ["Tools/Image Compare"],
  "Icon": { "style": "ChameleonStyle", "name": "Picture" },
  "InitPyCmd": "..."
}
```

![139_image_compare](Images/139_image_compare.png)

This tool has been added to [Default Python Source](#default-python-source) and can be used directly.

###### Notes on menu

The menu items are separated by `/`, for example `Tools/Image Comparison`, which means that `Tools` is a menu group and `Image Compare` is a menu item under the menu group.

The MenuEntries field supports multiple menu entries, although in most cases, a tool only needs one menu entry. Currently, this feature supports adding menu items to the blue Chameleon button in the toolbar, and will support adding menu items to other locations in the future.

###### Add icon

The `Icon` field can be used to add icons to menu items, and the specific method is similar to the method of adding icons to menu items in `MenuConfig.json`.

###### Feature enable switch

A new configuration item `MenuFromToolsJsonEnabled` has been added to Config.ini to control whether to enable the function of reading menu entries from Json files. The default value is `True`.

##### Slate

###### Added support for `SDPIScaler`

The `SDPIScaler` widget can control the scaling ratio of its child components. The usage is as follows:

```python
    "SDPIScaler":
    {
        "Aka": "Scaler",
        "DPIScaler": 1.0,
        "Content": {
            ...
        }
}
```

- `SDIPScaler` is similar to widgets such as `SBox` that have a child widget, and also has a `Content` field to specify its child widget.

- Within `ChameleonData`, the scaling ratio of the SDPIScaler widget can be set through the newly added `set_dpi_scale` method.

###### Other widgets

- `SDropTarget` adds the `OverrideBackgroundImagePadding` field to set the Padding of the `SDropTarget` background image.

- `SComboBox` adds the keyword: `InitiallySelectedItem`, which specifies the initially selected item of the `SCoboBox`.

- `SEditableText`, `SEditableTextBox` adds the `IsPassword` field to specify whether it is a password input box.

- `SImage` adds support for the `Tile` field to specify the SImage in repeat mode. The optional values are:
  - NoTile no repeat, default behavior
  - Horizontal horizontal repeat
  - Vertical vertical repeat
  - Both horizontal and vertical repeat

##### ChameleonData

- Add `set_image_data_base64` Set the SImage's image data from base64 string

- Add `set_image_data_from_memory` Set the SImage's image data from memory

- Optimize the performance of `set_image_data` in UE5

- `set_image_data`, `set_image_data_from_memory`, `set_image_from_path`, `set_image_from` and other methods add two new parameters: Tint and Tiling, used to set the color and repeat mode of SImage

- Add `set_image_data_from_texture2d` to directly set the image of the `SImage` in the UI through the `Texture2D` in the project
- Added `set_desired_size_override` to set the desired size of SImage
- Added `get_chameleon_desired_size` to get the desired size of the entire interface of Chameleon Tool.

##### PythonRBFLib (Experimental)

A new module has been added to use RBF (Radial Basis Function) interpolation in Python

- unreal.PythonBPLib.rbf
- unreal.PythonBPLib.set_rbf_params_deminsion
- unreal.PythonBPLib.rbf_fun
- Added UObject: unreal.PythonRBFTarget
- Added UObject: unreal.PythonRBFFunction
- Added UObject: unreal.UPythonRBFValues

##### PythonTextureLib

- Add `get_texture2d_content` to get the content of the 8-bit texture and return a byte array

##### Console Command

Add debug command `TAPython.OverrideEnable 1`

Enter this command in the CMD debug window, and the contents of the `DefaultResource` directory in the default resource of the plugin will replace the contents of the `TA/TAPython` directory in the current project.

<b>CAUTION</b><br>This command will overwrite the contents of the `TA/Python` directory and will not delete the contents of the directory. Please make a backup before using it.
{: .alert .alert-warning}

##### Default Python Source

###### Add example tool Image Compare

![139_image_compare](Images/139_image_compare.png)

Compare the differences between two images, such as comparing the rendering content of the scene and the rendering content of the wireframe mode

![G41_image_compare_scene](Images/G41_image_compare_scene.webp)

Or compare two different textures

![G42_image_compare_texture](Images/G42_image_compare_texture.webp)

###### The Widget Gallery adds examples of `SSplitter` and `SDPI` widgets

Add icons

- BackgroundGrid.png
- BackgroundGridRed.png

#### Changes

##### Config.ini

Set `LogOnTickWarnings` of `config.ini` default value to False

#### Fixed

- Fix potential issues with SImage in SetColorAndOpacity
- Fix the problem that json is not imported in Utilities/Utils.py
- Fix the error of ResizeWindow when the interface cannot be found

### v1.2.0

#### Add Support for UE 5.3

#### ChameleonData

- `set_image_data` The first parameter raw_data of set_image_data supports compressed data in Zlib format

For example, the code used to fill SImage before is:

```Python
self.data.set_image_data(self.ui_image, img.data.tobytes(), width, height, channel_num)
```

change to:

```Python
self.data.set_image_data(self.ui_image, zlib.compress(img.data.tobytes()), w, h, channel_num)
```

with the same result, you will get a faster execution speed, which will be 1/3~20 times faster, depending on the image content.

Note:

- Use the compressed data, you need to specify the number of channels of the image.
- It is recommended to use a lower compression rate to avoid the negative benefits caused by the increase in time consumption during the compression process.

```Python
    compressor = zlib.compressobj(level=1)  # use fast compression or use zlib.compress()
    compressed_data = compressor.compress(im.tobytes()) + compressor.flush()
    self.data.set_image_data(self.ui_image, compressed_data, w, h, channel_num)
```

#### PythonBPLib

Add more viewport and projection matrix related interfaces

- Add `set_level_viewport_camera_fov` Set the fov of level viewport camera
- Add `get_level_viewport_camera_aspect` Get the aspect of level viewport camera
- Add `get_level_viewport_size` Get the size of level viewport
- Add `get_viewport_pixels_as_texture` Get the content of first active viewport as Texture2D. UE5 only.
- Add `get_viewport_pixels_as_data` Get the raw pixels from first active viewport as RawData
- Add `calculate_projection_matrix` Calculate the Projection Matrix by fov and near plane
- Add `calculate_view_matrix` Calculate the View Matrix by ViewLocation and ViewRotation.
- Add `calculate_vp_matrix` Calculate the ViewProjection Matrix by ViewLocation, ViewRotation, fov and near plane.
- Add `calculate_inv_view_projection_matrix` Calculate the inverse ViewProjection Matrix by ViewLocation, ViewRotation, fov and near plane.
- Add `project_world_to_view` Project world position to view position.
- Add `frustum_trace` Trace rays against the world using a specific profile in a gird in Frustum and return the hits. UE5 only.

##### Add Struct： TAPythonPrimitiveHitResult

unreal.TAPythonPrimitiveHitResult is used to add more return data for HitResult.

- `component` (PrimitiveComponent): [Read-Write]
- `hit_locations` (Array[Vector]): [Read-Write]
- `hit_normals` (Array[Vector]): [Read-Write]
- `is_this_triangles_vertex_all_visible` (Array[bool]): [Read-Write]
- `screen_normals` (Array[Vector]): [Read-Write]
- `screen_positions` (Array[Vector2D]): [Read-Write]
- `transform` (Transform): [Read-Write]
- `triangle_ids` (Array[int32]): [Read-Write] The index of output in the expression

#### PythonMeshLib

Add more interfaces for DynamicMesh

- Add `set_uvs_from_camera_projection` Project the DynamicMesh to specified UVSet in current view. UE5 only.
- Add `get_visible_triangles` Get the visible triangles of DynamicMesh in current view. UE5 only.
- Add `rasterize_and_trace_triangles_uv` Trace the visibility of DynamicMesh in current view.(Experimental). UE5 only.
- Add `trace_dynamic_mesh_triangles_visibility` Trace the visibility of DynamicMesh's triangles in current view. UE5 only.
- Add `get_triangles_face_normal_in_view` Get the face normal of DynamicMesh in current view. (Experimental). UE5 only.
- Add `cal_triangles_derivatives` Calculate the merged ddxy of DynamicMesh's triangles in current view. UE5 only.
- Add `export_normal_and_derivatives` Export the current normal and mip of DynamicMesh in current view as raw data. (Experimental). UE5 only.

#### PythonTextureLib

- Add `create_texture2d` Create a Texture2D with specified size which has no uasset file. UE5 only.
- Add `finish_compilation_texture` Wait for the texture to finish compiling. UE5 only.
- Add parameter FlipY to `create_texture2d_from_raw`, default is False

#### Menus

Add menu items for Blueprint Editor

- `OnBlueprintEditorMenu` Add menu items to Blueprint Editor

```json
    "OnBlueprintEditorMenu": {
        "name": "Python Menu On Control BP",
        "items":
        [
            {
                "name": "TA Python Blurprint Example",
                "items": [
                    {
                        "name": "Print Blueprint",
                        "command": "print(%asset_paths)"
                    }
                ]
            }
        ]
    }
```

The configuration items in Config.ini: `MenuConfigFilePath` and `PythonContentFolder` support absolute paths [Request from](https://github.com/cgerchenhp/UE_TAPython_Plugin_Release/discussions/18). Now we can share Chameleon Tools in different projects.

#### Default Resource

Add two default menu items to the global Context menu of the Chameleon tool. (UE5 only)

- "Log tool's json path" Log the json path of the current Chameleon tool's UI
- "Log instance variable name" Log the instance variable name of the current Chameleon tool in Python

##### Utils.py

Add `guess_instance_name` method to guess the instance variable name of the current Chameleon tool in Python

#### Fix

- Fix the warning of unreal.PythonBPLib.find_actor_by_name in UE5
- Fix the problem that the right-click menu item of Outline cannot be created in UE4
- Fix typo in some logs
- Remove some redundant logs

#### Experimental

Below is Experimental. It is only recorded here. There may be major changes later, and it is not recommended to use it in official tools.

##### Slate

Add support for SGraphPanel (Experimental), and EdGraphSchema_K2 is used by default.

##### ChameleonData

Add SGraphPanel related methods (Experimental):

Note: The following methods are "Experimental" functions, which may be removed later. It is only recorded here.

- Add `spawn_to_graph_by_class`
- Add `spawn_function_to_graph` Spawn a specified function of a module in SGraphPanel.
- Add `spawn_function_to_graph_with_spawner` Spawn a specified function of a module in SGraphPanel through a BPFunctionSpawner.
- Add `get_graph_panel_nodes` Get all nodes in SGraphPanel.
- Add `clear_graph_panel` Clear all nodes in SGraphPanel.
- Add `get_graph_selected_node` Get the selected nodes in SGraphPanel.
- Add `get_graph_panel_content_as_json` Get the content of SGraphPanel as JSON string
- Add `set_graph_panel_content_from_json` Set the content of SGraphPanel from JSON string.

Add a new BPLib to process Blueprint related content

##### PythonBPAssetLib(Experimental)

- Add `get_selected_nodes`
- Add `log_schema`
- Add `log_all_k2_nodes`
- Add `log_all_schemas` Log all available Schemas, and return UClass array
- Add `get_graph_node_by_name`
- Add `get_all_k2_nodes`
- Add `get_children_classes` Get the children classes from the specified UClass
- Add `get_classes_from_module` Get the UClass from the specified module name
- Add `get_bp_functions_spawners` Get the UFunction from the specified UClass
- Add `get_bp_function_spawner` Get the Spawner of the specified Blueprint function name, used to create nodes in SGraphPanel

### v1.1.0

#### Dynamic Creating Slate

![G33_Splinter_Button](Images/G33_Splinter_Button.gif)

The expample project of the "Splinter_Button" above is here:

<https://github.com/cgerchenhp/TAPython_ButtonDivision_Example>

The biggest change in TAPython v1.1 is the addition of a feature that allows widgets to be directly added, inserted, and deleted through Python code. With this feature, we can dynamically add widgets to the tool during runtime. This function is particularly useful for displaying widgets of an unknown quantity.

![G34_dynamic_widgets](Images/G34_dynamic_widgets.gif)

#### ChameleonData

- Added `chameleon_data_instance.set_content_from_json`, which is used to set sub-widgets for `SBox`, `SBorder`, `SCheckBox`, `SBox`, and `SButton` components.
- Added `chameleon_data_instance.append_slot_from_json`, which is used to add sub-widgets to Slots for `SHorizontalBox`, `SVerticalBox`, `SScrollBox`, `SGridPanel`, `SUniformGridPanel`, `SUniformWrapPanel`, `SOverlay`, `SCanvas`, and `SSplitter`.
- Added `chameleon_data_instance.insert_slot_from_json`, which is used to add sub-widgets at a specified Slot index for `SHorizontalBox`, `SVerticalBox`.
- Added `chameleon_data_instance.remove_widget_at`, which is used to remove the widget at the specified location. This is applicable to all the widgets mentioned above.
- Added `chameleon_data_instance.get_all_akas`, which is used to get all Aka names in the chameleon tool.
- Added `chameleon_data_instance.get_widget_path`, which is used to get the Slate path of the widget through its Aka name.

### [v1.0.11](https://github.com/cgerchenhp/UE_TAPython_Plugin_Release/releases/tag/v1.0.11-ue5.2.0)

#### Add Support for UE 5.2

#### Documentation

In the past two months, TAPython has completed the update of the initial version of the document, and the subsequent documents will be iterated on the existing basis.

The document address in the plugin is updated to the new url: <https://www.tacolor.xyz/tapython/welcome_to_tapython.html>

#### Slate

- Add "Modal Window", available options: InitTabSize, SizingRule (UserSized, FixedSize, Autosized), TabLabel, SupportsMinimize, SupportsMaximize, IsFloatingWindow. For details, please refer to: [Modal Window](https://www.tacolor.xyz/tapython/modal_window.html)

##### Add

- Add the "%SelectionType" field to the OnSelectionChanged of SComboBox. Valid values for the field are: "OnKeyPress", "OnNavigation", "OnMouseClick", "Direct"
- Add support for Font in SMultiLineEditableTextBox
- Add support for ForegroundColor in SMultiLineEditableTextBox
- Add support for ColorAndOpacity in SMultiLineEditableText
- Add support for Font in SEditableTextBox
- Add support for ColorAndOpacity in SEditableTextBox
- Add support for TextStyle in SEditableText, SEditableTextBox, SMultiLineEditableText, and SMultiLineEditableTextBox
- Add support for VAlign and HAlign in SGridPanel
- Add support for BackgroundColor in SEditableTextBox and SMultiLineEditableTextBox

##### Fix

- Set the default `VAlign` of the middle element in SHeader to `Center`
- Set the maximum refresh rate for `OnTick` to 60hz
- Modify the log level when some Widget properties are missing
- Fix the false warning of unhandled `VAlign` and `HAlign` in SCanvas

#### Default Resources

- Add ModalWindow example resource "./ChameleonGallery/example_modal_window.json"
- Remove the "IsModalWindow" field originally in "ChameleonGallery.json". This field will be exclusively used for "ModalWindow"
- Add "DisUnrealStub.py" to separate the huge unreal.py Stub file into individual files by class for easier viewing and code completion in PyCharm and similar tools, see [here](http://tacolor.xyz/tapython/auto_complete_for_tapython.html#python-code)
- Modify the default size of Chameleon Sketch to avoid scrollbar's flicker in some cases

#### ChameleonData

- Add `unreal.ChameleonData.snapshot_sketch` command for capturing the current Sketch panel
- Add `chameleon_data_instance.get_top_scroll_box_offsets(json_path)` for getting the offset of the top scroll box in Chameleon Tool.
- Add `chameleon_data_instance.get_scroll_box_offsets(aka_name)` for getting the offset of the scroll box in Chameleon Tool with the given name.

- `chameleon_data_instance::set_image_from_path(aka_name, image_file_path)` supports using absolute paths
- Add SetMinAspectRatio/SetMaxAspectRatio for SBox
- Add `chameleon_data_instance.set_min_aspect_ratio` and `chameleon_data_instance.set_max_aspect_ratio` for setting the min/max aspect ratio of the given SBox

#### Python Editor API

##### Add

- Add `unreal.PythonBPLib.get_class_path_name` for getting the path name of the given object's class
- Add `unreal.PythonBPLib.get_viewport_linear_color_pixels` for getting the pixels of the viewport as a linear color array
- `unreal.PythonBPLib.exec_python_command`, add `force_game_thread` option to allow Python code to execute on the main thread. When we execute code in a sub-thread, if we need to modify the UI content, we can specify to modify it in the main thread through the `force_game_thread` option (the UI content can only be modified in the Game thread).

##### Fix

- Fix the issue with the incorrect IsAltDown behavior in `unreal.PythonBPLib.get_modifier_keys_state()`

### v1.0.10

The Intermediate directory is added to the package and includes UnrealEditor-TAPython.lib (UE4Editor-TAPython.lib in UE4) to make compatibility with the automated build system. At the same time, add the corresponding .dll for DebugGame mode.

#### Slate

##### Add support for SWebBrowser

Adding support for SWebBrowser allows you to embed WebBrowser in the tool window, which can be helpful in some situations, such as embedding the internal pipeline tool in the python tool in Unreal Editor.

![Web_browser](Images/066_web_browser.png)

Using the SWebBrowser widget, the web browser plug-in is required. It is disabled by default. We must enable the plug-in before using it

![SWebBrowser Plugin](Images/066_web_browser_plugin.png)

##### Widgets

- Added "SizeRule" attribute for the SSplitter widget. Optional values are "FractionOfParent" and "SizeToContent",

- And more attributes for SColorBlock and SColorPicker

##### ChameleonData

- GetVisibility

Get the current visibility status of the widget.

- Set/GetColor

They are used for getting and setting the color of the widget.

More APIs for SWebBrowser widget though ChameleonData.

- LoadURL
- GetURL
- LoadPageFromString
- ReloadPage
- GetTitleTextOfPage
- IsPageLoaded
- IsPageLoading
- CanGoBack
- GoBack
- CanGoForward
- GoForward
- BindUobjectToBrowser
- UnbindUobjectToBrowser

##### ChameleonTool

- The tool's wind can be set with "IsModalWindow" or "HasMinimizeMaximizeButton" to hide the maximize button.

If IsModalWindow is set to True, Tab is still a nomad type and we can still dock to other Windows.

Known issue: the maximize button reappears after the window is floated from the docked window.

#### Menu

- Add "HasSection" attribute, which defaults to True, used to hide the Section text above the menu item when creating a menu with ToolMenus Anchor.

##### Add a configurable menu for PhysicsAssetEditor and ControlRigEditor

As the Material Editor, we can add custom menus for Physics Asset Editor and Control Rig Editor now.

```JSON
    "OnPhysicsAssetEditorMenu": {
        "name": "Python Menu On Physics Asset Editor",
        "items":
        [
            {
                "name": "TA Python Physics Asset Example",
                "items": [
                    {
                        "name": "Print Physics Asset",
                       "command": "print(%f)"
                    }
                ]
           }
        ]
     }
```

##### Add menu in ToolMenus Anchor

We can add a TAPython menu where the UE ToolMenus can.

```JSON
    "ControlRigEditor.RigHierarchy.ContextMenu": {
        "name": "Python Menu On Control Rig Editor",
        "items": [
            {
                "name": "Rigging Tools",
                "command": "print('Rigging Tools')",
                "icon": {
                    "style": "ChameleonStyle",
                    "name": "Resources.Chameleon_32x_png"
                }
            }
        ]
    }
```

And we can add a context menu for object's component in Detail views.

```
    Kismet.SubobjectEditorContextMenu: {
        ...
    }
```

###### Console Command

```
TAPython.RefreshToolMenus
```

"TAPython.RefreshToolMenus" can be used to refresh the "ToolMenus" menus, other menus will be auto-refreshed and not need this command

#### Editor Lib

##### PythonBPLib

- GetModifierKeyState

GetModifierKeyState Get the modifier key states(Ctrl, Shift, Alt, etc.), so we used it to display an optional dialog or menu.

- SnapshotDetails

We can tank a snapshot of the entire Details window via 'snapshot_details'. The file will be saved to <Your_project>\Saved\Screenshots\WindowsEditor\ObjectDetailProperties. Note we need to make sure the focus is on the Details window.

![object_detail_snapshot](Images/066_object_detail_snapshot.png)

##### PythonTestLib

- CancelDelayCallById

Cancel the specified DelayCall by ID.

##### Add PhysicsAssetLib

We got a new editor library: PhysicsAssetLib, as its name, it's for PhysicsAsset Editing.

| Function Name                     | Description                                                         |     |
| :-------------------------------- | :------------------------------------------------------------------ | :-- |
| get_selected_bodies_indexes       | Get the indexes of the selected bodies in Physics Asset Editor      |     |
| rotate_selected_body              | Set the rotation of the selected body in Physics Asset Editor       |     |
| rotate_selected_constraint        | Set the rotation of the selected constraint in Physics Asset Editor |     |
| get_body_center                   | Get the center value of the specified body                          |     |
| set_body_center                   | Set the center value of the specified body                          |     |
| get_body_rotation                 | Get the rotation value of the first body                            |     |
| get_bodies_rotations              | Get the rotation value of the first body                            |     |
| set_body_rotation                 | Set the rotation value of the specified body                        |     |
| get_body_radius                   | Get the Radius value of the body                                    |     |
| set_body_radius                   | Set the Radius value of the body                                    |     |
| get_body_length                   | Get the rotation value of the first body                            |     |
| set_body_length                   | Get the rotation value of the first body                            |     |
| get_body_size                     | Get the Size value of the box body                                  |     |
| set_body_size                     | Set the Size value of the box body                                  |     |
| scale_body                        | Scale the specified body                                            |     |
| get_edited_physics_assets         | Get all PhysicsAsset currently being tracked with open editors      |     |
| get_physics_asset_from_top_window | Get the PhysicsAsset from the top opened editor window.             |     |
| get_selected_item_names           | Get all the selected items name in PhysicsAsset editor window.      |     |
| select_body_by_name               | Select the Body by name in PhysicsAsset editor window.              |     |
| select_body_by_names              | Select the Bodies by name in PhysicsAsset editor window.            |     |
| select_shape_by_name              | Select the Shape by name in PhysicsAsset editor window.             |     |
| select_shape_by_names             | Select the Shapes by name in PhysicsAsset editor window.            |     |
| select_constraint_by_name         | Select the constraint by name in PhysicsAsset editor window.        |     |
| select_constraint_by_names        | Select the constraints by name in PhysicsAsset editor window.       |     |
| add_constraints                   | Add constraint to specified bodies                                  |     |
| get_skeleton_hierarchy            | Get the bones hierarchy                                             |     |
| get_bodies_hierarchy              | Get all the bodies names and their parent bone's index              |     |
| get_constraints_names             | Get all the constraint's display names of PhysicsAsset              |     |
| get_bone_indexes_of_constraint    | Get the parent and child bone's indexes of the specified Constraint |     |
| get_bone_index_from_body          | Get the first Body under the specified bone                         |     |
| get_bodies_from_bone              | Get the Bodies under the specified bone                             |     |
| get_constraint_instance_accessor  | Get the ConstraintInstanceAccessor from PhysicsAsset                |     |
| reset_constraint_properties       | Reset the specified Constraint's values                             |     |
| update_profile_instance           | Update the Profile according to the specified Constraint            |     |
| break_constraint_accessor         | Get the Owner and Constraint Index from ConstraintInstanceAccessor  |     |

#### Fixed

- The "Margin" of STextBlock is not working.
- The "OnTextChanged" and "OnTextCommitted" callback are not working when the input text is empty. (delete the text with backspace)

### v1.0.9

#### Add PythonTestLib

A new editor lib PythonTestLib has been added to TAPython to complete the test cases of all the [extended APIs](https://www.tacolor.xyz/pages/PythonEditorLib.html).

![gif](Images/G_017_TestCases_short_s.gif)

In the test cases repo [UE_TAPython_Plugin_TestCases](https://github.com/cgerchenhp/UE_TAPython_Plugin_TestCases), more than 200 PythonLib APIs has been tested.

##### Get logs from python

Now we can get the contents of the Output Log, which we can use to validate the operation result from the editor.

Note that Logs are the same content as Output Log in the editor, but they are separate. Clearing Log in Output Log will not affect what PythonTestLib.get_log() returns, and vice visa

- [get_logs](https://www.tacolor.xyz/pages/PythonEditorLib/PythonTestLib.html#get_logs)
- [clear_log_buffer](https://www.tacolor.xyz/pages/PythonEditorLib/PythonTestLib.html#clear_log_buffer)

A new setting parameters LogNumberLimit in Config.ini will limit the maximum number of log buffers. The default size is 10240.

##### Call python command with delay and repetition

In the test case, I used [delay_call](https://www.tacolor.xyz/pages/PythonEditorLib/PythonTestLib.html#delay_call), pushing the python scripting, then waiting for the editor to complete its asynchronous tasks, or waiting for the window to refresh, and so on.

- [delay_call](https://www.tacolor.xyz/pages/PythonEditorLib/PythonTestLib.html#delay_call)
- [cancel_delay_call](https://www.tacolor.xyz/pages/PythonEditorLib/PythonTestLib.html#delay_call)

#### Slates

##### OnMapChangedCmd

Add "OnMapChangedCmd" to the Chameleon tool for executing Python commands when changing maps.

Usage:

- Clean references in Chameleon tool when unload map to avoid memory leaks
- Sync the UI when changing map

For example, I fixed the crash when using ObjectDetailViewer tool and then loading another level, as the queried object will referenced by ObjectDetailViewer. :-(

```json
    "OnMapChangedCmd": "chemeleon_objectDetailViewer.on_map_changed(%map_change_type)",
```

```python
    def on_map_changed(self, map_change_type_str):
        # remove the reference, avoid memory leaking when load another map.
        if map_change_type_str == "TearDownWorld":
            self.reset(bResetParameter=False)
        else:
            pass # skip: LoadMap, SaveMap, NewMap
```

###### parameters

- %world: Get the world of map operation

- %map_change_type: Get the operation type of changing map, "LoadMap", "SaveMap", "NewMap" or "TearDownWorld"

##### SDetailViewer

We can use SDetailViewer for showing the object properties.

![G_015_SDetailsView_s](Images/G_015_SDetailsView_s.gif)

- [set_object](https://www.tacolor.xyz/pages/ChameleonDataAPI.html#set_object) to SDetailsView

##### SMultiLineEditableTextBox

- Add "AlwaysShowScrollbars" bool field in SMultiLineEditableTextBox

- Add [ScrollTo](https://www.tacolor.xyz/pages/ChameleonDataAPI.html#scroll_to) function, for scrolling the scroll bar to the specified location

##### SetColorAndOpacity

Add [SetColorAndOpacity](https://www.tacolor.xyz/pages/ChameleonDataAPI.html#set_color_and_opacity) support for SScrollBox/SImage/STextBlock/SEditableText

#### PythonBPLib

- [ClearFolderColor](https://www.tacolor.xyz/pages/PythonEditorLib/PythonBPLib.html#clean_folder_color)
- [GetTAPythonVersion](https://www.tacolor.xyz/pages/PythonEditorLib/PythonBPLib.html#get_tapython_version)
- [GetLevelViewportCameraSpeed](https://www.tacolor.xyz/pages/PythonEditorLib/PythonBPLib.html#get_level_viewport_camera_speed)
- [SetLevelViewportCameraSpeed](https://www.tacolor.xyz/pages/PythonEditorLib/PythonBPLib.html#set_level_viewport_camera_speed)

![SetLevelViewportCameraSpeed](Images/063_camera_speed.png)

#### Fix

- remove incorrect waring logs when OnContextMenuOpening in SEditableTextBox was set.
- Fix PythonBPLib.SetFolderColor not immediate apply the color with existing directories
- Add more logs for PythonBPLib.SaveThumbnail.
- Remove redundant /All/Game", "/All/EngineData/" in the return value from PythonBPLib.GetSelectedFolder
- Fix PythonBPLib.SetSelectedFolder not work.
- Fix crash when param "comp" is null when calling PythonBpLib.set_anim_blueprint
- Fix PythonDataTableLib.SetPropertyByStringAt not work when "quote" in input values.
- Fix PythonBPLib.FixupRedirectorsInFolder not work when input value is a string.
- Fix create_landscape_proxy not work when SectionSize = 1
- Add Optional parameters QuadsSpaceOffsetX/Y for create_landscape_proxy_with_guid
- Fix crash when input value "asset_input_data" is null when calling PythonMeshLib.get_imported_original_mat_names.
- Fix crash when input value "socket" is null when calling PythonMeshLib.set_static_mesh_socket_name.
- Fix typo PythonMeshLib.get_selection_cast_shadow
- Add Deprecated warning in some PythonLib APIs to warn that some functions can use ue engine native functions instead.
- Add return value for PythonMeshLib.convert_mesh_to_static_mesh

### v1.0.8

#### Support MacOS

TAPython released its first version of MacOS Monterey (v1.0.8 for UE 5.0.3), although there are far fewer Unreal developers on the MAC than PC. If you have any problems, please let me know.

![0_49_tapython_osx_small](Images/049_tapython_osx_small.png)

#### Context Menu for Chameleon Tools (UE5 only)

##### Global Context Menu

Now, we can add the global context menu of the Chameleon Tool by adding "OnTabContextMenu" in the MenuConfig.json.

For example, the following example adds a menu item named "Reload This Tool" to all Chameleon Tools. The tool will re-launch when the user clicks the menu. If we use [this method](https://www.tacolor.xyz/TipsOfDay/Reload_python_when_launch_Chameleon_Tool.html) to reload the python module when we open the tool, we can quickly reload both the interface and python logic, which is very convenient when developing the tools.

![049_images/reload simple example](Images/G_014_ReloadLogic_short.gif)

MenuConfig.json:

```JSON
"OnTabContextMenu":{
    "name": "TA Python Tab",
    "items": [
        {
            "name": "Reload This tool",
            "command": "unreal.ChameleonData.request_close(%tool_path); unreal.ChameleonData.launch_chameleon_tool(%tool_path)"
        }
    ]
}
```

##### Individual Context for each Chameleon Tool

Each Chameleon Tool can also add its own context menu. The way of adding menu is similar to the [Global Context Menu](#global-context-menu): add the "OnTabContextMenu" subitem in the Json file of tool's json file, and add the menu content to it.

For example, add a custom context menu for MinimalExample

```JSON
{
    "TabLabel": "Example",
    "InitTabSize": [200, 123],
    "InitTabPosition": [180, 200],
    "InitPyCmd": "import Example; chameleon_example = Example.MinimalExample.MinimalExample(%JsonPath)",
    "Root":
    {
        ...
    },
    "OnTabContextMenu":{
        "items": [
            {
                "name": "Reset Click Count",
                "command": "chameleon_example.reset_click_count()"
            }
        ]
    }
}
```

Or a menu item that switches the tool to "Development Mode" for your tool.

![049_development_mode](Images/049_development_mode.png)

Tips:

- These new context menu only support UE5, now
- OnTabContextMenu also support sub menu items

##### New Content Menu for **Material Editor**

One of the most **important** features in this release is the addition of support for the Material Editor.

Now we can add custom menu items directly to the material editor and pass the material instance that we are currently editing to the python script so that we can "play with" the material nodes directly in python.

The _%asset_paths_ in the following example will be replaced by the TAPython with an array of paths to the material currently being edited, which usually has only one element.

With the [APIs](#more-pythonmateriallib-apis) added to PythonMaterialLib in this release, we can fully script the material expression nodes via Python.

![G013_get_node_as_r](Images/G013_get_node_as_r.gif)

MenuConfig.json:

```Json
    "OnMaterialEditorMenu": {
        "name": "Python Menu On Material Editor",
        "items":
        [
            {
                "name": "TA Python Material Example",
                "items": [
                    {
                        "name": "Print Editing Material / MF",
                        "command": "print(%asset_paths)"
                    },
                    {
                        "name": "Log Editing Nodes",
                        "command": "editing_asset = unreal.load_asset(%asset_paths[0]); unreal.PythonMaterialLib.log_editing_nodes(editing_asset)"
                    },
                    {
                        "name": "Selected Nodes --> global variable _r",
                        "command": "_r = unreal.PythonMaterialLib.get_selected_nodes_in_material_editor(unreal.load_asset(%asset_paths[0]))"
                    }
                ]
            }
        ]
    },
```

#### Slates

##### SScrollBox

- [get_scroll_box_offsets](https://www.tacolor.xyz/pages/ChameleonDataAPI.html#get_scroll_box_offsets)
- [set_scroll_box_offsets](https://www.tacolor.xyz/pages/ChameleonDataAPI.html#set_scroll_box_offsets)

Now we can calculate the size of all content in the whole ScrollBox from the Offset, ScrollOffsetOfEnd，ViewFraction，ViewOffsetFraction, etc. Then use [SnapshotChameleonWindow](https://www.tacolor.xyz/pages/ChameleonDataAPI.html#snapshot_chameleon_window) to capture the contents of the entire tool window, including the parts of ScrollBox that are **not shown**.

##### SButton

Add _%widgetPath_ keyword in JSON

It will pass the widget path of the current clicked button to python code, so we can figure out which SButton was clicked, when we import the External JONS file multi-times.

#### More Control with Chameleon Tool's Window

- [Flash the Chameleon Tool][2]

  When we need to remind the user to a specified tool, we can use the flash_chameleon_window.

![flash window](Images/G_016_flash_window.gif)

- [get/set Chameleon Tools size](https://www.tacolor.xyz/pages/ChameleonDataAPI.html#get_chameleon_window_size)

- [get/set Chameleon Tools position](https://www.tacolor.xyz/pages/ChameleonDataAPI.html#get_chameleon_window_position)

- [SnapShot The Whole Chameleon Window](https://www.tacolor.xyz/pages/ChameleonDataAPI.html#flash_chameleon_window)

We can capture the contents of the entire chameleon tool window, including the parts of ScrollBox that are not shown.

For example, the ChameleonGallery tool that comes with the plugin is over 3,000 pixels height and wrapped in ScrollBox, which we can also save as an image at once.

![snap gallery](Images/G_015_snapshot.gif)

The following code will calculate the size of the contents in the entire tool window, then take the snapshot.

```Python
    def get_full_size_of_this_chameleon(self):
        current_size = unreal.ChameleonData.get_chameleon_window_size(self.jsonPath)
        scrollbox_offsets = self.data.get_scroll_box_offsets(self.ui_scrollbox)
        height_full = scrollbox_offsets["ScrollOffsetOfEnd"] / (1.0 - scrollbox_offsets["viewFraction"])
        height_full += 48   # add title bar
        return current_size.x, round(height_full)

    def on_button_Snapshot_click(self):
        full_size = self.get_full_size_of_this_chameleon()
        saved_file_path = unreal.ChameleonData.snapshot_chameleon_window(self.jsonPath, unreal.Vector2D(*full_size))

        if saved_file_path:
            unreal.PythonBPLib.notification(f"UI Snapshot Saved:", hyperlink_text = saved_file_path
                                            , on_hyperlink_click_command = f'chameleon_gallery.explorer("{saved_file_path}")')
        else:
            unreal.PythonBPLib.notification(f"Save UI snapshot failed.", info_level = 1)
```

#### More [PythonMaterialLib APIs](https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html)

Now we can iterate, create, and modify **Material Expression** nodes of Material and Material Function with Python. Including the nodes that cannot be created or modified in the MaterialEditingLibrary. For example, connect properties to World Position Offset, add Get/SetMaterialAttribute nodes, etc.

For more details and examples of material expressions can be found here: [How to manipulate Material Expressions Node in Material with Python in Unreal Engine](https://www.tacolor.xyz/Howto/Manipulate_Material_Expression_Nodes_Of_Material_With_Python_In_UE.html)

| PythonMaterialLib                                                                                                                                                                    | Description                                                                                                                 | Is New added |
| :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------- | :----------- |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_static_switch_parameter_values">get_static_switch_parameter_values</a>                             | Get the Static Switch Infos of material instance                                                                            |              |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#set_static_switch_parameter_value">set_static_switch_parameter_value</a>                               | Set the Static Switch Infos of material instance                                                                            |              |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#set_static_switch_parameters_values">set_static_switch_parameters_values</a>                           | Batch set the Static Switch's status of material instance.                                                                  |              |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_mf_static_switch_parameter">get_mf_static_switch_parameter</a>                                     | Get the Static Switch Infos of material function.                                                                           |              |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_static_parameters_summary">get_static_parameters_summary</a>                                       | Get the numbers of each StaticSwitchParameter of material instance.                                                         |              |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#log_mat">log_mat</a>                                                                                   | Log out all the connections in the material                                                                                 | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_material_expressions">get_material_expressions</a>                                                 | Log out all the Material Expressions in the material                                                                        | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_all_referenced_expressions">get_all_referenced_expressions</a>                                     | Get Material Expressions in the material with specified feature level                                                       | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_material_connections">get_material_connections</a>                                                 | Get all the connections in the material                                                                                     | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_material_function_connections">get_material_function_connections</a>                               | Get all the connections in the material function                                                                            | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_material_expression_input_names">get_material_expression_input_names</a>                           | Get the input pin's names of the material expression                                                                        | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_material_expression_output_names">get_material_expression_output_names</a>                         | Get the output pin's names of the material expression                                                                       | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_material_expression_captions">get_material_expression_captions</a>                                 | The captions of the material expression                                                                                     | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#set_shading_model">set_shading_model</a>                                                               | Set the shading model of the material, for the hidden shading model                                                         | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_material_expression_id">get_material_expression_id</a>                                             | Get the ParameterExpressionId of the material expression.                                                                   | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#log_mf">log_mf</a>                                                                                     | Log out all the connections in the material function                                                                        | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_material_function_expressions">get_material_function_expressions</a>                               | Get all the expressions in the Material Function                                                                            | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_material_function_output_expressions">get_material_function_output_expressions</a>                 | Get all the output expressions in the Material Function                                                                     | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_selected_material_nodes">get_selected_material_nodes</a>                                           | Get the selected nodes in material editor.                                                                                  | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#log_material_expression">log_material_expression</a>                                                   | Log Detail information of the MaterialExpression, include inputs, outputs etc.                                              | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#log_editing_nodes">log_editing_nodes</a>                                                               | Log Detail information of the Material or Material Function                                                                 | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_selected_nodes_in_material_editor">get_selected_nodes_in_material_editor</a>                       | Get the selected nodes in material editor.                                                                                  | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_hlsl_code">get_hlsl_code</a>                                                                       | Get the HLSL code of the Material                                                                                           | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_shader_map_info">get_shader_map_info</a>                                                           | Get the ShaderMaps infos in string format.                                                                                  | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_material_content">get_material_content</a>                                                         | Get the material's content in JSON Format                                                                                   | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_material_function_content">get_material_function_content</a>                                       | Get the material function's content in JSON Format                                                                          | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#connect_material_expressions">connect_material_expressions</a>                                         | Create connection between two material expressions                                                                          | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#disconnect_expression">disconnect_expression</a>                                                       | Disconnection the material expression's input                                                                               | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#connect_material_property">connect_material_property</a>                                               | Connect a material expression output to one of the material property inputs (e.g. diffuse color, world position offset etc) | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#disconnect_material_property">disconnect_material_property</a>                                         | Disconnect the material property input                                                                                      | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#get_material_proper_str_from_guid">get_material_proper_str_from_guid</a>                               | Get EMaterialProperty in string format from a guid                                                                          | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#gen_guid_from_material_property_str">gen_guid_from_material_property_str</a>                           | Generate a Guid from EMaterialProperty                                                                                      | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#add_input_at_expression_set_material_attributes">add_input_at_expression_set_material_attributes</a>   | Add an Attribute Get Type pin for material expression "GetMaterialAttributes"                                               | Yes          |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonMaterialLib.html#add_output_at_expression_get_material_attributes">add_output_at_expression_get_material_attributes</a> | Add an Attribute Get Type pin for material expression "GetMaterialAttributes"                                               | Yes          |

---

### v1.0.7

#### SImage

Add Mouse Event for SImage

- OnMouseMove
- OnMouseEnter
- OnMouseLeave events

With the three mouse events, our python code can use them to perform more complex operations based on the user's mouse input in SImage.

The %uv, %mouse_flags in the following example will be automatically replaced with the UV coordinates of the mouse in SImage and the pressed state of the left, middle and right mouse button

```JSON
{
    "SImage": {
        "DesiredSizeOverride": [200, 200],
        "Aka": "ImageCanvas",
        "OnTick": "your_tool.on_tick()",
        "OnMouseLeave": "your_tool.on_mouse_leave(%mouse_flags)",
        "OnMouseMove": "your_tool.on_mouse_move(%uv, %mouse_flags)"
    }
}
```

![Painter](Images/G011SlatePainter_small.webp)

The user's operation in SImage is taken as Stable Fluid function's input, then using result drive the volume cloud with [set_render_target_data][3] function of PythonTextureLibs.

![PaintCloud](Images/G011_clouds_summary.gif)

#### Add More Editor APIs

[PythonStructLib](https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html)

- [GetVariableDefaultValue](https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html#get_variable_default_value)

[PythonBPLib](https://www.tacolor.xyz/pages/PythonEditorLib/PythonBPLib.html)

- [BreakSoftObject](https://www.tacolor.xyz/pages/PythonEditorLib/PythonBPLib.html#break_soft_object)

- [Notification](https://www.tacolor.xyz/pages/PythonEditorLib/PythonBPLib.html#notification)

  Two new optional parameters in notifications were added, for adding a specify hyperlinks and the custom python function that executes when click. So we can quickly jump to a specific location or open a hyperlink.

#### [PythonTextureLib](https://www.tacolor.xyz/pages/PythonEditorLib/PythonTextureLib.html)

- [CreateTexture2DFromRaw](https://www.tacolor.xyz/pages/PythonEditorLib/PythonTextureLib.html#create_texture2d_frow_raw)
- [SetRenderTargetData](https://www.tacolor.xyz/pages/PythonEditorLib/PythonTextureLib.html#set_render_target_data)
- [GetRenderTargetRawData](https://www.tacolor.xyz/pages/PythonEditorLib/PythonTextureLib.html#get_render_target_raw_data)

More information and example about modify RenderTexture2D and SImage can be found [here](https://www.tacolor.xyz/Modify_SImage_Content_And_Set_Pixels_to_RenderTarget_in_Unreal_Engine.html).

#### Fix

- PythonStructLib.get_guid_from_friendly_name not return the correct guid.

[2]: https://www.tacolor.xyz/pages/ChameleonDataAPI.html#flash_chameleon_window
[3]: https://www.tacolor.xyz/pages/PythonEditorLib/PythonTextureLib.html#set_render_target_data

### v1.0.6

Added:

- Support Unreal Engine 5.0.3
- Support Unreal Engine 4.27.2
- Support Unreal Engine 4.26.2
- Add an optional parameter: "friendly name" to PythonStructLib.add_variable and PythonStructLib.add_directory_variable
- Better warning message for PythonDataTableLib.set_property_by_string when "row_name" or "column_name" not exists in datatable

Fixed:

- The Chameleon tab's reference not released when the project closes.

### v1.0.5

[PythonEnumLib](https://www.tacolor.xyz/pages/PythonEditorLib/PythonEnumLib.html) and [PythonStructLib](https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html) has been added to [Python Editor Libs](https://www.tacolor.xyz/pages/PythonEditorLib.html), [PythonDataTableLib](https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html) also adds more python/blueprint callable functions.

| PythonEnumLib                                                                                                                      | PythonStructLib                                                                                                                              | PythonDataTableLib                                                                                                                        |
| :--------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------- |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonEnumLib.html#get_display_name_map">get_display_name_map</a>           | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html#log_var_desc">log_var_desc</a>                                   | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#get_data_table_struct_path">get_data_table_struct_path</a> |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonEnumLib.html#set_enum_items">set_enum_items</a>                       | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html#log_var_desc_by_friendly_name">log_var_desc_by_friendly_name</a> | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#get_data_table_struct">get_data_table_struct</a>           |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonEnumLib.html#get_enum_len">get_enum_len</a>                           | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html#get_variable_description">get_variable_description</a>           | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#get_table_as_json">get_table_as_json</a>                   |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonEnumLib.html#get_display_name_by_index">get_display_name_by_index</a> | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html#get_guid_from_friendly_name">get_guid_from_friendly_name</a>     | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#get_row_names">get_row_names</a>                           |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonEnumLib.html#set_display_name">set_display_name</a>                   | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html#get_guid_from_property_name">get_guid_from_property_name</a>     | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#get_column_names">get_column_names</a>                     |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonEnumLib.html#get_description_by_index">get_description_by_index</a>   | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html#get_variable_names">get_variable_names</a>                       | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#get_shape">get_shape</a>                                   |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonEnumLib.html#set_description_by_index">set_description_by_index</a>   | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html#get_friendly_names">get_friendly_names</a>                       | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#remove_row">remove_row</a>                                 |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonEnumLib.html#get_name_by_index">get_name_by_index</a>                 | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html#is_unique_friendly_name">is_unique_friendly_name</a>             | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#add_row">add_row</a>                                       |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonEnumLib.html#move_enum_item">move_enum_item</a>                       | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html#add_variable">add_variable</a>                                   | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#duplicate_row">duplicate_row</a>                           |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonEnumLib.html#is_bitflags_type">is_bitflags_type</a>                   | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html#add_directory_variable">add_directory_variable</a>               | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#rename_row">rename_row</a>                                 |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonEnumLib.html#set_bitflags_type">set_bitflags_type</a>                 | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html#remove_variable_by_name">remove_variable_by_name</a>             | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#reset_row">reset_row</a>                                   |
| <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonEnumLib.html#get_cpp_form">get_cpp_form</a>                           | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html#rename_variable">rename_variable</a>                             | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#move_row">move_row</a>                                     |
|                                                                                                                                    | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonStructLib.html#change_variable_default_value">change_variable_default_value</a> | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#get_row_name">get_row_name</a>                             |
|                                                                                                                                    |                                                                                                                                              | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#get_column_name">get_column_name</a>                       |
|                                                                                                                                    |                                                                                                                                              | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#get_flatten_data_table">get_flatten_data_table</a>         |
|                                                                                                                                    |                                                                                                                                              | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#get_property_as_string">get_property_as_string</a>         |
|                                                                                                                                    |                                                                                                                                              | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#get_property_as_string_at">get_property_as_string_at</a>   |
|                                                                                                                                    |                                                                                                                                              | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#set_property_by_string">set_property_by_string</a>         |
|                                                                                                                                    |                                                                                                                                              | <a href="https://www.tacolor.xyz/pages/PythonEditorLib/PythonDataTableLib.html#set_property_by_string_at">set_property_by_string_at</a>   |

In short, we can use Python to do almost everything you did manually in the editor with **User defined ENum, User Defined Struct and DataTable**. More details and examples can be found [here](https://www.tacolor.xyz/Howto/How_To_Create_User_Defined_ENum_Struct_DataTable_with_Python_in_UE5.html).

### v1.0.4

Support more slates:

#### Now we can create widge: [SSplitter](https://www.tacolor.xyz/pages/Widgets/SSplitter.html)

![G006_widget_SSplitter](Images/G006_widget_SSplitter.gif)

#### And [SExpandableArea](https://www.tacolor.xyz/pages/Widgets/SExpandableArea.html)

![G006_widget_SExpandableArea](Images/G006_widget_SExpandableArea.gif)

Two APIs was added in [ChameleonData](https://www.tacolor.xyz/pages/ChameleonDataAPI.html) for [SExpandableArea](https://www.tacolor.xyz/pages/Widgets/SExpandableArea.html):

1. bool GetIsExpanded(const FName AkaName)
2. void SetIsExpanded(const FName AkaName, bool bExpanded, bool bAnimated=false)

```
data.get_is_expanded(aka_name) -> bool
    Get the Expanded state of Specified SExpandableArea
    note: Supported widgets: SExpandableArea.
    note: added in v1.0.4

    Args:
        aka_name (Name): The aka name of the widget

    Returns:
        bool: Is Expanded or not.
```

```
 data.set_is_expanded(aka_name, expanded, animated=False) -> None
     Set the Expanded state of Specified SExpandableArea
     note: Supported widgets: SExpandableArea.
     note: added in v1.0.4

     Args:
         aka_name (Name): The aka name of the widget
         expanded (bool): Is Expanded or not.
         animated (bool): Expanded with animation or not.
```

#### Add Context menu in Outline window

Now we can add context menu in Outline window, with the "OnOutlineMenu" field in MenuConfig.ini.

```json
    "OnOutlineMenu": {
        "name:": "Python Menu On OutlineMenu",
        "items":
        [
            {
                "name": "Print selected actors",
                "command": "print(unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_selected_level_actors())"
            }
        ]
    },
```

![G009_context_menu_in_outline](Images/G009_context_menu_in_outline.gif)

#### Add configurable icons in front the menu item

![024_icons_in_menus](Images/024_icons_in_menus.png)

The .png and.svg files in the plugin resource directory will be added to "ChameleonStyle" automatically. Then we can use it for menu items.

- We can specify the icon of a menu item with a relative path of the icon image in the plug-in resource directory.

```json
    {
        "name": "Chameleon Shelf Tool",
        "ChameleonTools": "../Python/ShelfTools/Shelf.json",
        "icon": {
            "ImagePathInPlugin": "Resources/briefcase_32x.png"
        }
    },
```

- Or use ImageBrush directly in the style. For instance, the image brushes in FEditorStyle, FCoreStyle

```json
{
  "name": "Minimal Example",
  "ChameleonTools": "../Python/Example/MinimalExample.json",
  "icon": {
    "style": "ChameleonStyle",
    "name": "Flash"
  }
}
```

#### The Chameleon UI .json file can reference other json files

Now the Chameleon UI json file can reference other Json files. Nested references are supported, but circular references need to be avoided

```json
{
  "autoWidth": true,
  "SBox": {
    "WidthOverride": 480,
    "Content": {
      "ExternalJson": "ZeldaWorldMapEditor_Buttons.json"
    }
  }
}
```

#### pros

- Reduce the complexity and size of a single json file
- reuse part ui code

#### cons

- The UI json files becomes less intuitive and more obscure
- The Widget path logged in the console window is not the same as the Json crumb path shown in PyCharm. As PyCharm don't know that another json content has being "import" here.

#### recommendation

- Put the repetitive ui code (such as 16x16 map buttons) or the ui code which generated by other script into an "external" json file.

#### The number of shortcut keys has been increased to 10

The number of shortcuts that can be configured in ExitorSettings has now been increased to 10. It will be a configurable number in later version.

##### Add "BorderBackgroundColor" of SBorder

```json
{
  "SBorder": {
    "BorderBackgroundColor": [1, 0.5, 0, 1],
    "BorderImage": {
      "Style": "FEditorStyle",
      "Brush": "ErrorReporting.EmptyBox"
    }
  }
}
```

#### Add More API in PythonBPLib

- GetViewportPixels
  Now we can grab and get the content of viewport. Use it in tools widgets:

![025_snap_in_editor](Images/025_snap_in_editor.png)

Or send it to other device, for example, I send the viewport content to my MacroKeyboard. I think this is the smallest screen which displays Unreal Engine viewport content :D

![G008_ue_screen_image_to_pico](Images/G008_ue_screen_image_to_pico.gif)

- ViewportRedraw

Force the viewport Redraw

- GetObjectFlags

We can get the EObjectFlags of a UObject.

![026_object_flags](Images/026_object_flags.png)

- GetLevelViewportCameraFov

- GetActorsFromFolder
  Get the actors in Specified folder in outline

- FindActorsByLabelName

Find the actor by it's "label name" not the "actor name"

#### Config.ini

- add LogOnTickWarnings in config.ini

```ini
  LogOnTickWarnings=True
```

This option controls whether a warning is printed when the user uses the keyword OnTick.

ChameleonTools has a hidden keyword that has not been mentioned: "OnTick". The python code in it is executed during Slate updates, which are much more frequent than viewPort updates, So the py code can easily lower the editor's FPS.

"OnTick" is hidden because 99.9% of the time it is not needed and there are better ways to do it if there is a "real" need. So I don't recommend using OnTick and changing the LogOnTickWarnings setting.

#### Fix

- Fixed RequestClose failing after Chameleon dock to another window.

- Fixed unreal.PythonBp.get_all_objects crash, when some objects don't have "world"

- Fixed the incorrect display of the Breadcrumb in Python Tool: ObjectDetailViewer

- Fixed chameleonData.get_float_value failed with SSpinBox

- Fixed incorrect Padding setting in SBox

## Overview

TAPython is an Unreal Engine editor plugin for building Python-powered editor tools. It lets you create menus and native Slate UIs dynamically, iterate on UI changes without recompiling or restarting the editor, and use 300+ extended APIs for assets, materials, landscapes, viewports, and editor automation.

![Tools Preview](Images/001_tools_preview_small.png)

Thanks to all TAPython stargazers!

[![Star History Chart](https://api.star-history.com/svg?repos=cgerchenhp/UE_TAPython_Plugin_Release&type=Date)](https://star-history.com/#cgerchenhp/UE_TAPython_Plugin_Release&Date)

## Editor Modes: interactive viewport tools without C++

Create custom Editor Modes with **JSON-defined UI and Python logic**. No C++ is required, and live hot reloading lets you iterate quickly. Handle mouse and keyboard input, add viewport-overlay UI, and build interactive painting, sculpting, placement, and similar workflows.

![TAPython Editor Mode example](Images/153_editor_mode_preview.png)

[Learn how to create Editor Modes with TAPython](https://www.tacolor.xyz/Howto/create_editor_modes_with_tapython.html).

## Features

- Use Unreal Engine's built-in Python integration across supported UE4 and UE5 releases.
- Create native Slate UIs dynamically, with support for 43+ widget types.
- Configure Main Menu, toolbar, and Content Browser context-menu entries.
- Define Slate-like interfaces in JSON and preview UI changes in real time without reloading.
- Bind Python commands to Slate widgets and update UI content from Python.
- No engine-source modifications are required. See the [release history](#whats-new) for version-specific compatibility.
- Use 300+ extended Editor APIs for assets, materials, landscapes, viewports, and editor automation.

![Sketch Editing Gif](Images/G000_SketchEditing.gif)

## How to Install

### Prerequisites

TAPython relies on Unreal Engine's built-in **Python Editor Script Plugin**. Enable it for your project, then refer to Epic's [Scripting the Unreal Editor Using Python](https://dev.epicgames.com/documentation/en-us/unreal-engine/scripting-the-unreal-editor-using-python) guide.

![Python](Images/002_python_plugin_tiltle.png)

### Steps

1. Download the TAPython release that matches your Unreal Engine version from [GitHub Releases](https://github.com/cgerchenhp/UE_TAPython_Plugin_Release/releases), then extract the `TAPython` folder into `<Your_UE_Project>\Plugins`.
   ![release](Images/003_release_page_at_github.png)

```
    Your_UE_Project
    ├── Content
    ├── ...
    └── Plugins
        └── TAPython       # Place the plug-in here
            ├── Binaries
            ├── Config
            └── Content
            └─ ...
```

2. Launch the project. By default, if `<Your_UE_Project>\TA` does not already exist, TAPython copies its initial resources there on the first launch. Open **Edit > Project Settings > Plugins > Python**, add `<Your_UE_Project>\TA\TAPython\Python` under **Additional Paths**, and then restart the editor.

![Project Setting Image](Images/004_project_settings_setted.png)

3. Click the **Gallery** icon in the main toolbar. You should see a green check mark, as shown below.

![SketchIconOnMainBar](Images/020_gallery_menu.png)

A green check mark and the text **Python Path Ready** appear at the top of the Gallery.

![Python Path Is Ready](Images/006_gallery_path_is_ready.png)

If a red cross is displayed, check the Project Settings entry above.

![Python Path Is not Ready](Images/007_gallery_path_is_not_ready.png)

## Quick Start

The plug-in package includes several menu items and four example tools.

The source repository for the default resources is [TAPython DefaultResources](https://github.com/cgerchenhp/TAPython_DefaultResources).

### Menu Items

- Content Browser context-menu entries
- Context-menu entries for selected assets
- Main-menu entries
- Toolbar icons

![menu gifs](Images/G005_menus.gif)

### Sketch Tool for designing and refining UIs

![005_sketch_icon_on_mainbar](Images/005_sketch_icon_on_mainbar.png)

The **Sketch Tool** is a live UI-design tool. When you save changes to `<Your_UE_Project>\TA\TAPython\Python\ChameleonSketch\ChameleonSketch.json`, its UI updates immediately (see the GIF below). Use it to rapidly prototype tool interfaces and refine their layout and parameters.

![G000_SketchEditing](Images/G000_SketchEditing.gif)

The default Sketch Tool is shown below. Edit `ChameleonSketch.json` in any text editor and save it to see your changes. The JSON syntax is straightforward, and the examples below provide a useful starting point.

![012_default_sketch](Images/012_default_sketch.png)

---

### Example Tools

All four example tools are written entirely in Python, without a single line of C++ code.

![013_Chameleon_menu](Images/013_Chameleon_menu.png)

#### Tool 1: MinimalExample

![MinimalExample](Images/G001_MinimalExample.gif)

This tool demonstrates how to create a native Slate UI from a JSON file and Python code. Clicking the button invokes Python, which sends the click count back to the UI.

The example consists of a 30-line JSON file and a 15-line Python file, and it can be made even smaller.

Tools built this way are called **Chameleon Tools**.

`MinimalExample.json`

```
    {
        "TabLabel": "Example",
        "InitTabSize": [200, 123],
        "InitTabPosition": [680, 150],
        "InitPyCmd": "import Example; chameleon_example = Example.MinimalExample.MinimalExample(%JsonPath)",
        "Root":
        {
            "SVerticalBox":
            {
                "Slots": [
                    {
                        "SButton": {
                            "Text": "Click Me",
                            "HAlign": "Center",
                            "VAlign": "Center",
                            "OnClick": "chameleon_example.on_button_click()"
                        }
                    },
                    {
                        "SEditableTextBox":
                        {
                            "IsReadOnly": true,
                            "Aka": "InfoOutput",
                            "Text": ""
                        }
                    }
                ]
            }
        }
    }
```

`MinimalExample.py`

```
    # -*- coding: utf-8 -*-
    import unreal
    from Utilities.Utils import Singleton


    class MinimalExample(metaclass=Singleton):
        def __init__(self, jsonPath:str):
            self.jsonPath = jsonPath
            self.data = unreal.PythonBPLib.get_chameleon_data(self.jsonPath)
            self.ui_output = "InfoOutput"
            self.clickCount = 0

        def on_button_click(self):
            self.clickCount += 1
            self.data.set_text(self.ui_output, "Clicked {} time(s)".format(self.clickCount))
```

---

#### Tool 2: Shelf

Shelf is a Maya-style shortcut shelf. It demonstrates changing widget visibility and using `SDropTarget`.

Users can drag items onto the shelf, then click an item to run custom Python code or open a Chameleon Tool.

![shelf gif](Images/G002_shelf.gif)

| Item type                | Action                                          |
| ------------------------ | ----------------------------------------------- |
| Assets                   | Select the saved assets in the Content Browser. |
| Folder                   | Open the saved folder in the Content Browser.   |
| Actors                   | Select the saved actors in the level.           |
| Text (Python snippet)    | Run it as Python code.                          |
| Chameleon Tool JSON file | Launch the Chameleon Tool.                      |

You can customize the Python code to fit your workflow.

---

#### Tool 3: Object Detail Viewer

![Object Detail Viewer](Images/014_object_viewer.png)

Object Detail Viewer is an inspector for Unreal Engine objects. It shows the functions and properties of any `UObject`. Double-click a property to inspect its child properties. The screenshot above shows the value of `Floor_14(actor).static_mesh_component.static_mesh.static_materials[0]`.

In comparison mode, differences between two `UObject`s are highlighted. This is useful for exploring unfamiliar Unreal object types.

![Object Detail Viewer use](Images/G003_ObjectDetailViewer.gif)

#### Tool 4: Chameleon Gallery

Chameleon Gallery demonstrates common Slate widgets and their JSON descriptions. See the [Chameleon Gallery](https://www.tacolor.xyz/tapython/chameleon_gallery.html) for supported widgets and API documentation.

![Gallery Gif](Images/G004_gallery_preview.gif)

## Documentation

See the [TAPython documentation](https://www.tacolor.xyz/tapython/welcome_to_tapython.html) for tutorials, setup guidance, and API references.

## FAQ

### Q. Does TAPython support UE4?

**A:** Yes. TAPython was first developed for UE 4.21, and historical releases are available for UE 4.26 and 4.27. Choose the build that matches your engine version.

### [More FAQs](https://www.tacolor.xyz/pages/TAPython.html#faq)

## Links

- [How-to guides](https://www.tacolor.xyz/category/howto.html)
- [Chameleon Gallery](https://www.tacolor.xyz/tapython/chameleon_gallery.html)
- [ChameleonData API](https://www.tacolor.xyz/pages/ChameleonDataAPI.html)
- [Supported Slate widgets](https://www.tacolor.xyz/pages/SupportedSlates.html)
- [Extended Python API](https://www.tacolor.xyz/pages/PythonEditorLib.html)

## License and source availability

The precompiled TAPython release artifacts published in [GitHub Releases](https://github.com/cgerchenhp/UE_TAPython_Plugin_Release/releases) are licensed under the [MIT License](LICENSE). This permission applies only to the artifacts for which cgerchenhp owns or controls the copyright. Unreal Engine and third-party components remain subject to their own licenses and notices.

The original TAPython source code is not included in this repository and is not currently available. No source release date is promised. Because these releases are precompiled, a plugin built for a different Unreal Engine version or a customized engine may report build-ID, module, or ABI compatibility errors; use the release that matches the target engine version.

## Contributing and feedback

- Suggestions and feedback are welcome.
- If you encounter a problem, [email the maintainer](mailto:chpsemail@gmail.com) with a clear description, screenshots, and relevant log output.
- Please also report unclear wording or documentation errors.
