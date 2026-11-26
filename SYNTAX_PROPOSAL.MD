- python code lives inside src folder no matter what.
- every py file has its own identical md file inside the hsrc folder.
- every folder (src is also included) has its own SUMMARY.md and KEYWORD.md files.
- SUMMARY.md file will explain the including code structures for the folder. There won't be recursive explanations for subfolders.
- Every free text maximize KEYWORDS usage and always follow ASD STE instructions.

```markdown
# Name-Of-The-Folder

## Description

In this section, there will be the summary for the folder. It only answers the "what is it for?" question. Explain in one short sentence firstly then explain the details with bullet points.

## Architecture

| Object | Kind | Description |
| --- | --- | --- |
| filename or the subfolder name | file or folder | one or two sentence short explanation for it |

### Object-Name (it will be implement for every single one)

In this section, there will be the summary for the folder. It only answers the "what is it for?" question. Explain in one short sentence firstly then explain the details with bullet points.
```

and KEYWORDS.md will have a syntax like this:

```markdown
# Keywords

## Keyword-Name

### Description

In this section, there will be the summary for the folder. It only answers the "what is it for?" question. Explain in one short sentence firstly then explain the details with bullet points.

### Instructions

That part explains what steps are being covered with the sole definition of the keyword. It will be human readable however following strict pseudo code keywords:

1. DROP null columns
2. DOME something etc etc. (The pseudo code keyword space needs to be worked on)
```

- You may say that a name of keyword can be used in different levels and the one in deepest layer overrides the its above. This is simple OOP architecture principal, nothing new. Note that to have a successful working architecture, i need to implement 4 OOP principals in a level. Have some thoughts on this.

- There is also Python code mirror files. They will have that kind of template:

```markdown
# Name_Of_The_File

In this section, there will be the summary for the folder. It only answers the "what is it for?" question. Explain in one short sentence firstly then explain the details with bullet points.

## Arguments

| Name | Type | Description | Value |
| --- | --- | --- | --- |
| name of the variable | datatype but the syntax for this will be the identical with python's | one or two sentence short explanation for it | if it has a value put it in there, if its value is coming from somewhere else then mention it too. For example, let's have a keyword USER on top level keywords file that explains the value comes from user input. |

## Methods

| Name | Scope | Returns | Description |
| --- | --- | --- |
| name of the method | public or private | datatype but the syntax for this will be the identical with python's | one or two sentence short explanation for it |

### Method-Name

#### Arguments

| Name | Type | Description | Value |
| --- | --- | --- | --- |
| name of the variable | datatype but the syntax for this will be the identical with python's | one or two sentence short explanation for it | if it has a value put it in there, if its value is coming from somewhere else then mention it too. For example, let's have a keyword USER on top level keywords file that explains the value comes from user input. |

#### Instructions

### Instructions

That part explains what steps are being covered with the sole definition of the keyword. It will be human readable however following strict pseudo code keywords:

1. DROP null columns
2. DOME something etc etc. (The pseudo code keyword space needs to be worked on)

## Classes

### Class-Name

In this section, there will be the summary for the folder. It only answers the "what is it for?" question. Explain in one short sentence firstly then explain the details with bullet points.

#### __init__

Same goes with method section rules

#### Method Name

Same goes with method section rules
```

- The @ and `` usages have their own meanings. @KEYWORD-NAME is the true use for keywords and the other one is used for showing paths. Consider this: "...Then text data is cleansed with `TextHandler.clean`"

- I still need to work on default KEYWORDS for the top level of the file and the syntax for the pseudo code - free text hybrid sections.