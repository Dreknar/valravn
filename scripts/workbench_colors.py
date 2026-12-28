"""Workbench colors, grouped by the palette role that they use.

A reference is a role, a scale step, `dark|light`, or any of them with `@` and an alpha
in hex.
"""

# Roles of this theme as palette steps: (dark, light). They win over a palette role of the same
# name. The canvas (editor, terminal, activity bar) and the frame (side bars, chat, title bars) are
# neighboring steps, so the areas read apart without outlines. No background is pure black
ROLES = {
    "text": ("iron_100", "black"),
    "text_muted": ("iron_200", "iron_800"),
    "text_subtle": ("iron_300", "iron_700"),
    "text_disabled": ("iron_500", "iron_400"),
    "line_number": ("iron_400", "iron_600"),
    "canvas": ("niflheim_950", "white"),
    "frame": ("niflheim_975", "niflheim_50"),
    "highlight": ("niflheim_900", "fjord_50"),
    "field": ("niflheim_950", "fjord_100"),
    "code_block": ("niflheim_900", "fjord_50"),
    "raised": ("niflheim_900", "fjord_50"),
    "hover": ("niflheim_900", "fjord_100"),
    "hover_strong": ("niflheim_700", "fjord_200"),
    "slider": ("niflheim_500", "niflheim_600"),
    "separator": ("niflheim_700", "niflheim_200"),
    "edge": ("niflheim_950", "white"),
    "grip": ("niflheim_400", "niflheim_600"),
    "split": ("niflheim_975", "niflheim_100"),
    "button_quiet": ("niflheim_800", "fjord_100"),
    "line": ("niflheim_900", "niflheim_100"),
    "guide": ("niflheim_800", "niflheim_100"),
    "field_edge": ("niflheim_700", "niflheim_500"),
    "ansi_red": ("blood_400", "blood_700"),
    "ansi_green": ("yggdrasil_400", "yggdrasil_700"),
    "ansi_yellow": ("brass_400", "brass_700"),
    "ansi_blue": ("fjord_400", "fjord_700"),
    "ansi_magenta": ("warp_400", "warp_700"),
    "ansi_cyan": ("rune_400", "rune_700"),
    "ansi_bright_red": ("blood_300", "blood_600"),
    "ansi_bright_green": ("yggdrasil_300", "yggdrasil_600"),
    "ansi_bright_yellow": ("brass_300", "brass_600"),
    "ansi_bright_blue": ("fjord_300", "fjord_600"),
    "ansi_bright_magenta": ("warp_300", "warp_600"),
    "ansi_bright_cyan": ("rune_300", "rune_600"),
}

WORKBENCH_COLORS = [
    # Base surfaces
    ("canvas",
     "editor.background editorPane.background editorGutter.background tab.activeBackground "
     "tab.unfocusedActiveBackground breadcrumb.background terminal.background "
     "editorGroupHeader.noTabsBackground notebook.editorBackground welcomePage.background "
     "editorStickyScroll.background editorStickyScrollGutter.background "
     "modernEditorTab.activeBackground modernEditorTab.activeActionBackground "
     "activeSessionView.background diffEditor.unchangedCodeBackground "
     "multiDiffEditor.background peekViewEditorStickyScroll.background "
     "peekViewEditorStickyScrollGutter.background terminalStickyScroll.background "
     "editorOverviewRuler.background minimap.background editorMarkerNavigation.background"),
    ("canvas",
     "activityBar.background activityBarTop.background modernActivityBar.background "
     "modernActivityBar.inactiveBackground"),
    # The frame around the editor. The new look of Claude Code derives
    # its chat background and prompt field from sideBar.background
    ("frame",
     "sideBarSectionHeader.background panelSectionHeader.background sideBar.background "
     "sideBarTitle.background sideBarStickyScroll.background titleBar.activeBackground "
     "titleBar.inactiveBackground panel.background panelStickyScroll.background "
     "outputView.background outputViewStickyScroll.background editorGroupHeader.tabsBackground "
     "tab.inactiveBackground tab.unfocusedInactiveBackground peekViewEditor.background "
     "peekViewEditorGutter.background peekViewResult.background commandCenter.background "
     "surface.background modernUI.shellBackground modernUI.inactiveShellBackground "
     "modernEditorTab.inactiveBackground agents.background agentsPanel.background "
     "inactiveSessionView.background textBlockQuote.background "
     "walkThrough.embeddedEditorBackground welcomePage.tileBackground "
     "notebook.cellEditorBackground notebook.outputContainerBackgroundColor "
     "multiDiffEditor.headerBackground diffEditor.unchangedRegionBackground "
     "chat.requestBackground keybindingTable.rowsBackground tree.tableOddRowsBackground"),
    # Menus, pickers, tooltips, notifications and other floating parts
    ("raised",
     "editorWidget.background editorSuggestWidget.background editorHoverWidget.background "
     "editorHoverWidget.statusBarBackground quickInput.background quickInputTitle.background "
     "menu.background notifications.background notificationCenterHeader.background "
     "dropdown.background dropdown.listBackground checkbox.background debugToolBar.background "
     "debugExceptionWidget.background peekViewTitle.background breadcrumbPicker.background "
     "inlineChat.background editorActionList.background keybindingLabel.background "
     "keybindingTable.headerBackground settings.dropdownBackground settings.checkboxBackground "
     "agentFeedbackEditorWidget.background editorCommentsWidget.replyInputBackground "
     "listFilterWidget.background chat.avatarBackground radio.inactiveBackground "
     "commandCenter.activeBackground agentStatusIndicator.background"),
    ("hover",
     "list.hoverBackground tab.hoverBackground tab.unfocusedHoverBackground "
     "toolbar.hoverBackground modernEditorTab.hoverBackground "
     "modernEditorTab.hoverActionBackground modernTab.hoverBackground "
     "modernActivityBarItem.hoverBackground welcomePage.tileHoverBackground "
     "inputOption.hoverBackground radio.inactiveHoverBackground "
     "editorStickyScrollHover.background terminalStickyScrollHover.background "
     "notebook.cellStatusBarItemHoverBackground"),
    # Text
    ("text",
     "foreground editor.foreground sideBarTitle.foreground sideBarSectionHeader.foreground "
     "panelSectionHeader.foreground titleBar.activeForeground tab.activeForeground "
     "tab.unfocusedActiveForeground tab.hoverForeground tab.selectedForeground "
     "tab.unfocusedHoverForeground activityBar.foreground activityBarTop.foreground "
     "panelTitle.activeForeground input.foreground dropdown.foreground checkbox.foreground "
     "menu.foreground menubar.selectionForeground quickInput.foreground editorWidget.foreground "
     "editorSuggestWidget.foreground editorHoverWidget.foreground notifications.foreground "
     "notificationCenterHeader.foreground breadcrumb.focusForeground "
     "breadcrumb.activeSelectionForeground commandCenter.activeForeground list.hoverForeground "
     "list.activeSelectionForeground list.inactiveSelectionForeground list.focusForeground "
     "list.activeSelectionIconForeground list.inactiveSelectionIconForeground "
     "menu.selectionForeground quickInputList.focusForeground "
     "quickInputList.focusIconForeground editorSuggestWidget.selectedForeground "
     "editorSuggestWidget.selectedIconForeground peekViewTitleLabel.foreground "
     "peekViewResult.fileForeground peekViewResult.selectionForeground "
     "settings.headerForeground settings.settingsHeaderHoverForeground "
     "settings.dropdownForeground settings.checkboxForeground settings.textInputForeground "
     "settings.numberInputForeground terminal.foreground surface.foreground "
     "modernTab.activeForeground modernTab.hoverForeground modernEditorTab.activeForeground "
     "modernEditorTab.hoverForeground modernActivityBarItem.activeForeground "
     "modernActivityBarItem.hoverForeground editorLineNumber.activeForeground "
     "editorActionList.foreground editorActionList.focusForeground inlineChat.foreground "
     "agentsPanel.foreground agentsChatInput.foreground activeSessionView.foreground "
     "chat.avatarForeground keybindingLabel.foreground walkthrough.stepTitle.foreground "
     "charts.foreground editor.findMatchForeground inputOption.activeForeground "
     "scmGraph.historyItemHoverDefaultLabelForeground"),
    ("text_muted",
     "sideBar.foreground descriptionForeground icon.foreground breadcrumb.foreground "
     "tab.inactiveForeground tab.unfocusedInactiveForeground activityBar.inactiveForeground "
     "activityBarTop.inactiveForeground panelTitle.inactiveForeground commandCenter.foreground "
     "peekViewTitleDescription.foreground peekViewResult.lineForeground "
     "editorSuggestWidgetStatus.foreground inactiveSessionView.foreground "
     "diffEditor.unchangedRegionForeground editorGutter.foldingControlForeground "
     "search.resultsInfoForeground radio.inactiveForeground"),
    ("text_subtle",
     "input.placeholderForeground editor.placeholder.foreground titleBar.inactiveForeground "
     "commandCenter.inactiveForeground editorCodeLens.foreground list.deemphasizedForeground "
     "inlineChatInput.placeholderForeground agentsChatInput.placeholderForeground "
     "editorGhostText.foreground terminal.initialHintForeground editor.inlineValuesForeground "
     "editorInlayHint.foreground editorInlayHint.typeForeground "
     "editorInlayHint.parameterForeground git.blame.editorDecorationForeground "
     "gitDecoration.ignoredResourceForeground editor.foldPlaceholderForeground "
     "agentSessionReadIndicator.foreground"),
    ("line_number", "editorLineNumber.foreground charts.lines"),
    ("text_disabled",
     "disabledForeground checkbox.disabled.foreground editorLineNumber.dimmedForeground "
     "debugIcon.breakpointDisabledForeground testing.iconSkipped testing.iconUnset"),
    ("highlight",
     "checkbox.disabled.background editorInlayHint.background editorInlayHint.typeBackground "
     "editorInlayHint.parameterBackground"),
    # Borders and guides
    # Edges and title lines of the parts have the canvas color: the backgrounds do the separating
    ("edge",
     "surface.border modernPanel.border sideBar.border panel.border panelSection.border "
     "agentsPanel.border agentsBottomPanel.border modernActivityBar.border settings.sashBorder "
     "profiles.sashBorder chatManagement.sashBorder aiCustomizationManagement.sashBorder "
     "simpleFindWidget.sashBorder"),
    ("split",
     "editorGroup.border sideBySideEditor.horizontalBorder sideBySideEditor.verticalBorder "
     "terminal.border"),
    ("edge",
     "sideBarSectionHeader.border sideBarTitle.border activityBar.border "
     "panelSectionHeader.border panelTitle.border titleBar.border editorGroupHeader.tabsBorder "
     "editorGroupHeader.border tab.border"),
    ("grip", "modernSash.gripForeground"),
    ("line",
     "tab.lastPinnedBorder sideBarStickyScroll.border panelStickyScroll.border "
     "editorStickyScroll.border terminalStickyScroll.border diffEditor.border "
     "editorOverviewRuler.border editorRuler.foreground textSeparator.foreground "
     "notifications.border settings.headerBorder notebook.cellBorderColor "
     "notebook.cellToolbarSeparator notebook.inactiveSelectedCellBorder "
     "notebook.outputContainerBorderColor welcomePage.tileBorder multiDiffEditor.border "
     "agentsCard.border chat.requestBorder chat.requestCodeBorder chat.checkpointSeparator "
     "tree.tableColumnsBorder interactive.inactiveCodeBorder commandCenter.inactiveBorder "
     "textPreformat.border diffEditor.diagonalFill terminalOverviewRuler.border "
     "editor.snippetTabstopHighlightBorder"),
    ("border",
     "checkbox.border radio.inactiveBorder settings.checkboxBorder checkbox.selectBorder"),
    ("separator", "menu.separatorBackground pickerGroup.border"),
    ("field_edge",
     "input.border dropdown.border editorWidget.border editorHoverWidget.border "
     "editorSuggestWidget.border menu.border notificationCenter.border notificationToast.border "
     "widget.border commandCenter.border settings.dropdownBorder settings.dropdownListBorder "
     "settings.textInputBorder settings.numberInputBorder searchEditor.textInputBorder "
     "inlineChat.border debugToolBar.border keybindingLabel.border keybindingLabel.bottomBorder "
     "panelInput.border agentFeedbackEditorWidget.border agentFeedbackInputWidget.border "
     "button.secondaryBorder extensionButton.border agentsNewSessionButton.border "
     "editorCommentsWidget.resolvedBorder"),
    ("guide",
     "editorIndentGuide.background1 editorIndentGuide.background2 editorIndentGuide.background3 "
     "editorIndentGuide.background4 editorIndentGuide.background5 editorIndentGuide.background6 "
     "tree.inactiveIndentGuidesStroke"),
    ("iron_600|iron_400",
     "editorIndentGuide.activeBackground1 editorIndentGuide.activeBackground2 "
     "editorIndentGuide.activeBackground3 editorIndentGuide.activeBackground4 "
     "editorIndentGuide.activeBackground5 editorIndentGuide.activeBackground6 "
     "tree.indentGuidesStroke editorWhitespace.foreground terminalCommandGuide.foreground"),
    ("focus_ring",
     "focusBorder inlineChatInput.focusBorder agentsChatInput.focusBorder "
     "activityBar.activeFocusBorder sash.hoverBorder list.focusOutline "
     "list.focusAndSelectionOutline commandCenter.activeBorder settings.focusedRowBorder "
     "notebook.focusedCellBorder notebook.focusedEditorBorder listFilterWidget.outline "
     "interactive.activeCodeBorder menubar.selectionBorder"),
    ("black@80|black@29",
     "widget.shadow scrollbar.shadow listFilterWidget.shadow inlineChat.shadow "
     "sideBarStickyScroll.shadow panelStickyScroll.shadow editorStickyScroll.shadow "
     "diffEditor.unchangedRegionShadow"),
    # Chat panels. The Claude Code extension builds its chat from these colors
    ("field",
     "input.background inlineChatInput.background agentsChatInput.background "
     "settings.textInputBackground settings.numberInputBackground chat.requestBubbleBackground"),
    ("fjord_800|fjord_200", "chat.requestBubbleHoverBackground sideBarActivityBarTop.border"),
    ("fjord_600|fjord_500", "inlineChatInput.border agentsChatInput.border"),
    # Code blocks in the Markdown preview, tooltips and chats
    ("code_block", "textCodeBlock.background textPreformat.background"),
    ("fjord_300|fjord_700", "chat.slashCommandForeground"),
    # The main blue
    ("primary_solid",
     "button.background extensionButton.prominentBackground extensionButton.background "
     "activityBarBadge.background badge.background panelTitleBadge.background "
     "profileBadge.background agentsBadge.background agentsUnreadBadge.background "
     "progressBar.background welcomePage.progress.foreground extensionBadge.remoteBackground "
     "agentsNewSessionButton.background agentsUpdateButton.downloadedBackground "
     "inlineEdit.gutterIndicator.primaryBackground radio.activeBackground "
     "checkbox.selectBackground debugView.stateLabelBackground"),
    ("primary_solid_hover",
     "button.hoverBackground extensionButton.prominentHoverBackground "
     "extensionButton.hoverBackground agentsNewSessionButton.hoverBackground "
     "agentsUpdateButton.downloadingBackground"),
    ("primary_on_solid",
     "button.foreground extensionButton.prominentForeground extensionButton.foreground "
     "activityBarBadge.foreground badge.foreground panelTitleBadge.foreground "
     "profileBadge.foreground agentsBadge.foreground agentsUnreadBadge.foreground "
     "extensionBadge.remoteForeground agentsNewSessionButton.foreground "
     "inlineEdit.gutterIndicator.primaryForeground radio.activeForeground statusBar.foreground "
     "statusBar.noFolderForeground statusBar.debuggingForeground statusBarItem.hoverForeground "
     "statusBarItem.remoteForeground statusBarItem.remoteHoverForeground "
     "statusBarItem.prominentForeground statusBarItem.prominentHoverForeground "
     "statusBarItem.errorForeground statusBarItem.errorHoverForeground "
     "statusBarItem.warningForeground statusBarItem.warningHoverForeground "
     "statusBarItem.offlineForeground statusBarItem.offlineHoverForeground "
     "activityWarningBadge.foreground activityErrorBadge.foreground banner.foreground "
     "banner.iconForeground debugView.stateLabelForeground debugView.exceptionLabelForeground "
     "testing.message.error.badgeForeground testing.coverCountBadgeForeground "
     "inlineEdit.gutterIndicator.successfulForeground scmGraph.historyItemHoverLabelForeground"),
    ("white@40", "button.separator extensionButton.separator"),
    ("primary_border",
     "button.border radio.activeBorder inputOption.activeBorder peekView.border "
     "peekViewEditor.matchHighlightBorder inlineEdit.gutterIndicator.primaryBorder "
     "textBlockQuote.border editor.compositionBorder"),
    ("fjord_400|fjord_600",
     "tab.activeBorderTop tab.selectedBorderTop panelTitle.activeBorder "
     "activityBar.activeBorder activityBarTop.activeBorder terminal.tab.activeBorder "
     "editorCursor.foreground terminalCursor.foreground editorMultiCursor.primary.foreground "
     "textLink.foreground textLink.activeForeground editorLink.activeForeground "
     "notificationLink.foreground list.highlightForeground list.focusHighlightForeground "
     "editorSuggestWidget.highlightForeground editorSuggestWidget.focusHighlightForeground "
     "editorHoverWidget.highlightForeground pickerGroup.foreground "
     "settings.modifiedItemIndicator notebook.selectedCellBorder "
     "notebook.cellInsertionIndicator editorLightBulbAi.foreground chat.thinkingShimmer "
     "activityBar.dropBorder activityBarTop.dropBorder panel.dropBorder tab.dragAndDropBorder "
     "list.dropBetweenBackground editorGroup.dropIntoPromptBorder "
     "agentSessionSelectedBadge.border agentSessionSelectedUnfocusedBadge.border charts.blue "
     "chart.line scmGraph.historyItemRefColor scmGraph.foreground1 "
     "ports.iconRunningProcessForeground extensionIcon.verifiedForeground "
     "commentsView.unresolvedIcon editorCommentsWidget.unresolvedBorder "
     "editorGutter.commentUnresolvedGlyphForeground "
     "editorOverviewRuler.commentUnresolvedForeground gauge.foreground "
     "terminalOverviewRuler.cursorForeground"),
    ("iron_600|iron_400",
     "tab.unfocusedActiveBorderTop editorBracketMatch.border chart.axis chart.guide "
     "notebook.inactiveFocusedCellBorder"),
    ("brass_400|brass_600",
     "tab.activeModifiedBorder tab.unfocusedActiveModifiedBorder tab.inactiveModifiedBorder "
     "tab.unfocusedInactiveModifiedBorder editorLightBulb.foreground "
     "editorMultiCursor.secondary.foreground extensionIcon.starForeground "
     "mcpIcon.starForeground charts.yellow scmGraph.foreground2 "
     "editorOverviewRuler.findMatchForeground minimap.findMatchHighlight "
     "terminalOverviewRuler.findMatchForeground debugIcon.breakpointCurrentStackframeForeground"),
    ("canvas",
     "editorCursor.background terminalCursor.background editorMultiCursor.primary.background "
     "editorMultiCursor.secondary.background"),
    ("selection",
     "editor.selectionBackground list.activeSelectionBackground selection.background "
     "menu.selectionBackground menubar.selectionBackground quickInputList.focusBackground "
     "editorSuggestWidget.selectedBackground peekViewResult.selectionBackground "
     "terminal.selectionBackground tab.selectedBackground modernTab.activeBackground "
     "modernActivityBarItem.activeBackground modernEditorTab.activeHoverBackground "
     "modernEditorTab.activeHoverActionBackground modernEditorTab.selectedActionBackground "
     "editorActionList.focusBackground inputOption.activeBackground actionBar.toggledBackground "
     "toolbar.activeBackground list.focusBackground chat.slashCommandBackground"),
    ("fjord_900|fjord_100",
     "list.inactiveSelectionBackground list.inactiveFocusBackground "
     "editor.inactiveSelectionBackground terminal.inactiveSelectionBackground "
     "notebook.selectedCellBackground notebook.focusedCellBackground "
     "settings.focusedRowBackground scmGraph.historyItemHoverDefaultLabelBackground"),
    ("highlight",
     "activityBar.activeBackground activityBarTop.activeBackground agentsGradient.tintColor"),
    ("highlight@99", "editor.lineHighlightBackground"),
    ("highlight@59", "editor.inactiveLineHighlightBackground"),
    ("highlight@00", "editor.lineHighlightBorder"),
    # Translucent highlights inside the editor
    ("fjord_600@59|fjord_400@4d",
     "editor.selectionHighlightBackground editor.wordHighlightBackground "
     "editor.wordHighlightTextBackground editor.symbolHighlightBackground "
     "notebook.symbolHighlightBackground editor.linkedEditingBackground "
     "editor.hoverHighlightBackground terminal.hoverHighlightBackground "
     "minimap.selectionOccurrenceHighlight editorBracketMatch.background sideBar.dropBackground "
     "list.dropBackground editorGroup.dropBackground panelSection.dropBackground "
     "terminal.dropBackground"),
    ("kraken_500@66|kraken_400@66", "editor.wordHighlightStrongBackground"),
    ("fjord_800@66|fjord_200@66",
     "editor.rangeHighlightBackground editor.foldBackground editor.findRangeHighlightBackground "
     "editor.snippetTabstopHighlightBackground editor.snippetFinalTabstopHighlightBackground"),
    ("brass_700|brass_300", "editor.findMatchBackground terminal.findMatchBackground"),
    ("brass_600@66|brass_300@80",
     "editor.findMatchHighlightBackground terminal.findMatchHighlightBackground "
     "searchEditor.findMatchBackground peekViewEditor.matchHighlightBackground "
     "peekViewResult.matchHighlightBackground list.filterMatchBackground "
     "debugView.valueChangedHighlight"),
    ("brass_400|brass_700", "editor.findMatchBorder terminal.findMatchBorder"),
    ("slider@66|slider@4d", "scrollbarSlider.background notebookScrollbarSlider.background"),
    ("slider@99|slider@80",
     "scrollbarSlider.hoverBackground notebookScrollbarSlider.hoverBackground "
     "scrollbarSlider.activeBackground notebookScrollbarSlider.activeBackground"),
    ("slider@33|slider@26", "minimapSlider.background"),
    ("slider@4d|slider@40", "minimapSlider.hoverBackground minimapSlider.activeBackground"),
    ("button_quiet", "button.secondaryBackground"),
    ("hover_strong", "button.secondaryHoverBackground"),
    ("text", "button.secondaryForeground"),
    # Status bar
    ("frame|fjord_700",
     "statusBar.background statusBar.noFolderBackground statusBar.border "
     "statusBar.noFolderBorder"),
    ("selection|primary_solid", "banner.background"),
    ("fjord_700|fjord_800",
     "statusBarItem.hoverBackground statusBarItem.activeBackground "
     "statusBarItem.compactHoverBackground statusBarItem.prominentBackground "
     "statusBarItem.remoteHoverBackground"),
    ("fjord_600|fjord_800",
     "statusBarItem.remoteBackground statusBarItem.prominentHoverBackground"),
    ("white", "statusBarItem.focusBorder statusBar.focusBorder"),
    ("rust_700", "statusBar.debuggingBackground statusBar.debuggingBorder"),
    ("danger_solid",
     "statusBarItem.errorBackground activityErrorBadge.background "
     "debugView.exceptionLabelBackground testing.message.error.badgeBackground "
     "testing.message.error.badgeBorder"),
    ("danger_solid_hover", "statusBarItem.errorHoverBackground"),
    ("warning_solid", "statusBarItem.warningBackground activityWarningBadge.background"),
    ("warning_solid_hover", "statusBarItem.warningHoverBackground"),
    ("neutral_solid",
     "statusBarItem.offlineBackground testing.coverCountBadgeBackground "
     "inlineEdit.gutterIndicator.secondaryBackground"),
    ("neutral_solid_hover", "statusBarItem.offlineHoverBackground"),
    ("primary_on_solid", "inlineEdit.gutterIndicator.secondaryForeground"),
    ("neutral_border", "inlineEdit.gutterIndicator.secondaryBorder"),
    # States
    ("blood_400|blood_600",
     "errorForeground editorError.foreground list.errorForeground list.invalidItemForeground "
     "problemsErrorIcon.foreground notificationsErrorIcon.foreground "
     "editorOverviewRuler.errorForeground minimap.errorHighlight testing.iconErrored "
     "testing.iconFailed notebookStatusErrorIcon.foreground debugConsole.errorForeground "
     "debugTokenExpression.error editorBracketHighlight.unexpectedBracket.foreground "
     "listFilterWidget.noMatchesOutline charts.red debugIcon.breakpointForeground "
     "debugIcon.stopForeground debugIcon.disconnectForeground "
     "terminalCommandDecoration.errorBackground markdownAlert.caution.foreground "
     "gauge.errorForeground testing.peekBorder scmGraph.foreground4 "
     "editorMarkerNavigationError.background testing.uncoveredBorder "
     "mergeEditor.conflict.unhandledFocused.border"),
    ("brass_500|brass_600",
     "editorWarning.foreground list.warningForeground problemsWarningIcon.foreground "
     "notificationsWarningIcon.foreground editorOverviewRuler.warningForeground "
     "minimap.warningHighlight testing.iconQueued debugConsole.warningForeground "
     "markdownAlert.warning.foreground gauge.warningForeground editorUnicodeHighlight.border "
     "editorMarkerNavigationWarning.background mergeEditor.conflict.unhandledUnfocused.border "
     "mergeEditor.conflict.unhandled.minimapOverViewRuler"),
    ("rune_400|rune_600",
     "editorInfo.foreground editorHint.foreground problemsInfoIcon.foreground "
     "notificationsInfoIcon.foreground editorOverviewRuler.infoForeground minimap.infoHighlight "
     "debugConsole.infoForeground editorLightBulbAutoFix.foreground "
     "markdownAlert.note.foreground editorMarkerNavigationInfo.background "
     "testing.messagePeekBorder testing.message.info.decorationForeground "
     "scmGraph.historyItemRemoteRefColor scmGraph.foreground3 debugIcon.pauseForeground "
     "debugIcon.stepOverForeground debugIcon.stepIntoForeground debugIcon.stepOutForeground "
     "debugIcon.stepBackForeground debugConsoleInputIcon.foreground "
     "extensionIcon.preReleaseForeground extensionIcon.privateForeground "
     "notebookStatusRunningIcon.foreground notebookEditorOverviewRuler.runningCellForeground"),
    ("yggdrasil_400|yggdrasil_600",
     "testing.iconPassed testing.runAction notebookStatusSuccessIcon.foreground "
     "debugIcon.startForeground debugIcon.continueForeground debugIcon.restartForeground "
     "charts.green terminalCommandDecoration.successBackground markdownAlert.tip.foreground "
     "debugIcon.breakpointStackframeForeground commentsView.resolvedIcon testing.coveredBorder "
     "mergeEditor.conflict.handledFocused.border mergeEditor.conflict.handledUnfocused.border "
     "mergeEditor.conflict.handled.minimapOverViewRuler"),
    ("iron_500|iron_600",
     "terminalCommandDecoration.defaultBackground debugIcon.breakpointUnverifiedForeground "
     "editorGutter.commentGlyphForeground editorOverviewRuler.commentForeground "
     "editorGutter.commentDraftGlyphForeground editorOverviewRuler.commentDraftForeground "
     "editorGutter.commentRangeForeground"),
    ("warp_400|warp_600",
     "charts.purple scmGraph.foreground5 scmGraph.historyItemBaseRefColor "
     "markdownAlert.important.foreground"),
    ("rust_400|rust_600", "charts.orange"),
    ("thistle_400|thistle_600", "extensionIcon.sponsorForeground"),
    ("danger_fill",
     "inputValidation.errorBackground editorMarkerNavigationError.headerBackground "
     "testing.peekHeaderBackground gauge.errorBackground"),
    ("danger_border", "inputValidation.errorBorder"),
    ("danger_text", "inputValidation.errorForeground"),
    ("warning_fill",
     "inputValidation.warningBackground editorMarkerNavigationWarning.headerBackground "
     "gauge.warningBackground"),
    ("warning_border", "inputValidation.warningBorder"),
    ("warning_text", "inputValidation.warningForeground"),
    ("info_fill",
     "inputValidation.infoBackground editorMarkerNavigationInfo.headerBackground "
     "testing.messagePeekHeaderBackground"),
    ("info_border", "inputValidation.infoBorder"),
    ("info_text", "inputValidation.infoForeground"),
    ("brass_600@4d|brass_300@66",
     "editor.stackFrameHighlightBackground editorUnicodeHighlight.background"),
    ("yggdrasil_600@4d|yggdrasil_300@66", "editor.focusedStackFrameHighlightBackground"),
    ("blood_600@33|blood_300@4d", "testing.message.error.lineBackground"),
    ("rune_600@33|rune_300@4d", "testing.message.info.lineBackground"),
    # Git, diff and merge
    ("yggdrasil_400|yggdrasil_700",
     "gitDecoration.addedResourceForeground gitDecoration.untrackedResourceForeground "
     "chat.linesAddedForeground agentsMobileDiff.addedForeground "
     "scmGraph.historyItemHoverAdditionsForeground"),
    ("brass_400|brass_700",
     "gitDecoration.modifiedResourceForeground gitDecoration.stageModifiedResourceForeground "
     "chat.editedFileForeground agentsMobileDiff.modifiedForeground"),
    ("blood_400|blood_700",
     "gitDecoration.deletedResourceForeground gitDecoration.stageDeletedResourceForeground "
     "chat.linesRemovedForeground agentsMobileDiff.deletedForeground "
     "scmGraph.historyItemHoverDeletionsForeground"),
    ("rune_300|rune_700", "gitDecoration.renamedResourceForeground"),
    ("rust_400|rust_600", "gitDecoration.conflictingResourceForeground"),
    ("kraken_300|kraken_700", "gitDecoration.submoduleResourceForeground"),
    ("yggdrasil_500",
     "editorGutter.addedBackground minimapGutter.addedBackground "
     "editorOverviewRuler.addedForeground diffEditorOverview.insertedForeground "
     "editorMinimap.inlineChatInserted editorOverviewRuler.inlineChatInserted"),
    ("brass_500",
     "editorGutter.modifiedBackground minimapGutter.modifiedBackground "
     "editorOverviewRuler.modifiedForeground minimap.chatEditHighlight"),
    ("blood_500",
     "editorGutter.deletedBackground minimapGutter.deletedBackground "
     "editorOverviewRuler.deletedForeground diffEditorOverview.removedForeground "
     "editorOverviewRuler.inlineChatRemoved"),
    ("yggdrasil_700|yggdrasil_300", "editorGutter.addedSecondaryBackground"),
    ("brass_700|brass_300", "editorGutter.modifiedSecondaryBackground"),
    ("blood_700|blood_300", "editorGutter.deletedSecondaryBackground"),
    ("yggdrasil_700@4d|yggdrasil_200@66",
     "diffEditor.insertedLineBackground diffEditorGutter.insertedLineBackground "
     "inlineEdit.modifiedChangedLineBackground inlineEdit.modifiedBackground "
     "mergeEditor.change.background testing.coveredBackground"),
    ("yggdrasil_600@66|yggdrasil_300@80",
     "diffEditor.insertedTextBackground inlineEdit.modifiedChangedTextBackground "
     "inlineChatDiff.inserted mergeEditor.change.word.background "
     "testing.coveredGutterBackground"),
    ("blood_700@4d|blood_200@66",
     "diffEditor.removedLineBackground diffEditorGutter.removedLineBackground "
     "inlineEdit.originalChangedLineBackground inlineEdit.originalBackground "
     "testing.uncoveredBackground testing.uncoveredBranchBackground "
     "mergeEditor.changeBase.background"),
    ("blood_600@66|blood_300@80",
     "diffEditor.removedTextBackground inlineEdit.originalChangedTextBackground "
     "inlineChatDiff.removed mergeEditor.changeBase.word.background "
     "testing.uncoveredGutterBackground"),
    ("yggdrasil_600|yggdrasil_500",
     "inlineEdit.modifiedBorder inlineEdit.tabWillAcceptModifiedBorder "
     "inlineEdit.gutterIndicator.successfulBackground "
     "inlineEdit.gutterIndicator.successfulBorder"),
    ("blood_600|blood_500", "inlineEdit.originalBorder inlineEdit.tabWillAcceptOriginalBorder"),
    ("fjord_600", "diffEditor.move.border"),
    ("fjord_400|fjord_700", "diffEditor.moveActive.border"),
    ("verdigris_700@80|verdigris_300@99", "merge.currentHeaderBackground"),
    ("verdigris_800@66|verdigris_200@66",
     "merge.currentContentBackground mergeEditor.conflict.input1.background"),
    ("kraken_700@80|kraken_300@99", "merge.incomingHeaderBackground"),
    ("kraken_800@66|kraken_200@66",
     "merge.incomingContentBackground mergeEditor.conflict.input2.background"),
    ("iron_700@80|iron_300@99", "merge.commonHeaderBackground"),
    ("hover@66", "merge.commonContentBackground mergeEditor.conflictingLines.background"),
    ("verdigris_500", "editorOverviewRuler.currentContentForeground"),
    ("kraken_500", "editorOverviewRuler.incomingContentForeground"),
    ("iron_500", "editorOverviewRuler.commonContentForeground"),
    ("fjord_500@99",
     "editorOverviewRuler.selectionHighlightForeground "
     "editorOverviewRuler.wordHighlightForeground "
     "editorOverviewRuler.wordHighlightStrongForeground "
     "editorOverviewRuler.wordHighlightTextForeground "
     "editorOverviewRuler.rangeHighlightForeground editorOverviewRuler.bracketMatchForeground "
     "minimap.selectionHighlight"),
    # Bracket pairs
    ("fjord_300|fjord_700", "editorBracketHighlight.foreground1"),
    ("brass_300|brass_600", "editorBracketHighlight.foreground2"),
    ("thistle_300|thistle_600", "editorBracketHighlight.foreground3"),
    ("verdigris_300|verdigris_700", "editorBracketHighlight.foreground4"),
    ("rust_300|rust_600", "editorBracketHighlight.foreground5"),
    ("warp_300|warp_600", "editorBracketHighlight.foreground6"),
    ("fjord_500", "editorBracketPairGuide.activeBackground1"),
    ("brass_500", "editorBracketPairGuide.activeBackground2"),
    ("thistle_500", "editorBracketPairGuide.activeBackground3"),
    ("verdigris_500", "editorBracketPairGuide.activeBackground4"),
    ("rust_500", "editorBracketPairGuide.activeBackground5"),
    ("warp_500", "editorBracketPairGuide.activeBackground6"),
    # Terminal
    ("ansi_black", "terminal.ansiBlack"),
    ("ansi_red", "terminal.ansiRed"),
    ("ansi_green", "terminal.ansiGreen"),
    ("ansi_yellow", "terminal.ansiYellow"),
    ("ansi_blue", "terminal.ansiBlue"),
    ("ansi_magenta", "terminal.ansiMagenta"),
    ("ansi_cyan", "terminal.ansiCyan"),
    ("ansi_white", "terminal.ansiWhite"),
    ("iron_400|iron_700", "terminal.ansiBrightBlack"),
    ("ansi_bright_red", "terminal.ansiBrightRed"),
    ("ansi_bright_green", "terminal.ansiBrightGreen"),
    ("ansi_bright_yellow", "terminal.ansiBrightYellow"),
    ("ansi_bright_blue", "terminal.ansiBrightBlue"),
    ("ansi_bright_magenta", "terminal.ansiBrightMagenta"),
    ("ansi_bright_cyan", "terminal.ansiBrightCyan"),
    ("ansi_bright_white", "terminal.ansiBrightWhite"),
    # Icons and values follow the syntax styles
    ("type",
     "symbolIcon.classForeground symbolIcon.interfaceForeground symbolIcon.structForeground "
     "symbolIcon.enumeratorForeground symbolIcon.typeParameterForeground "
     "debugTokenExpression.type"),
    ("function",
     "symbolIcon.functionForeground symbolIcon.methodForeground "
     "symbolIcon.constructorForeground symbolIcon.eventForeground "
     "terminalSymbolIcon.methodForeground terminalSymbolIcon.aliasForeground"),
    ("variable",
     "symbolIcon.variableForeground symbolIcon.textForeground debugTokenExpression.value"),
    ("constant", "symbolIcon.constantForeground symbolIcon.enumeratorMemberForeground"),
    ("property",
     "symbolIcon.propertyForeground symbolIcon.fieldForeground debugTokenExpression.name "
     "symbolIcon.referenceForeground"),
    ("keyword", "symbolIcon.keywordForeground symbolIcon.keyForeground"),
    ("module",
     "symbolIcon.moduleForeground symbolIcon.namespaceForeground symbolIcon.packageForeground"),
    ("string", "symbolIcon.stringForeground debugTokenExpression.string"),
    ("integer",
     "symbolIcon.numberForeground symbolIcon.unitForeground debugTokenExpression.number"),
    ("language_constant",
     "symbolIcon.booleanForeground symbolIcon.nullForeground debugTokenExpression.boolean"),
    ("operator", "symbolIcon.operatorForeground"),
    ("punctuation",
     "symbolIcon.arrayForeground symbolIcon.objectForeground symbolIcon.fileForeground "
     "symbolIcon.folderForeground terminalSymbolIcon.fileForeground "
     "terminalSymbolIcon.folderForeground"),
    ("escape", "symbolIcon.snippetForeground symbolIcon.colorForeground"),
    ("option",
     "terminalSymbolIcon.optionForeground terminalSymbolIcon.flagForeground "
     "terminalSymbolIcon.argumentForeground"),
    ("string_unquoted", "terminalSymbolIcon.optionValueForeground textPreformat.foreground"),
    ("comment", "terminalSymbolIcon.inlineSuggestionForeground debugConsole.sourceForeground"),
    ("anchor",
     "terminalSymbolIcon.branchForeground terminalSymbolIcon.tagForeground "
     "terminalSymbolIcon.commitForeground"),
]
