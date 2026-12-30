# The libraries of blood_lib, version 4. The same file in every Blood repo: change it in blood_lib/scripts.
# In the Makefile: `include lib.mk`, and `libs` before everything that calls `blood`.
#   make libs                      with blood_lib as it lies next to this repo; lab clones it when it is not there
#   make libs LIB_BRANCH=NAME      lab first puts blood_lib on that branch, and brings it up to date
#   ... LIB_FORCE=1                and makes the branch when the Forge does not have it
# Nothing is pinned: it is always the newest of the branch, and a repo on development, integration or main gets that same branch.
# These also work with other targets: make build LIB_BRANCH=development
# `libs` also installs Blood and, for a program with a window, the UI libraries, when they are not there or
# have the wrong version. That is only a look, 0.1 second, when all is well.
BLOOD_LIB  ?= $(abspath $(dir $(lastword $(MAKEFILE_LIST)))../blood_lib)
LIB_BRANCH ?=
LIB_FORCE  ?=
export LIB_BRANCH
# The make of macOS looks for a plain command in the PATH it began with, unless its shell has an argument.
SHELL := /usr/bin/env bash
# A machine without a Clang of its own uses the one of the UI libraries.
ifeq ($(shell command -v clang),)
export BLOOD_CC ?= $(HOME)/.local/blood-ui/bin/ui-clang
endif

.PHONY: setup setup-check claude libs libs-here libs-update libs-check libs-pushed
setup: libs-here ## Look whether Blood, the libraries and the tools are there, and install what is missing
	@$(BLOOD_LIB)/scripts/setup.sh .

setup-check: libs-here ## Only look, and install nothing
	@$(BLOOD_LIB)/scripts/setup.sh . check

claude: libs-here ## How to let Claude see and use the windows of Blood programs
	@$(BLOOD_LIB)/scripts/setup.sh . claude

# One from before `setup` is brought up to date too.
libs-here:
	@[ -e $(BLOOD_LIB)/scripts/setup.sh ] || lab repo pull blood_code/blood_lib
	@[ -e $(BLOOD_LIB)/scripts/setup.sh ] || { echo "blood_lib is not in $(BLOOD_LIB), or it is too old" >&2; exit 1; }
ifneq ($(LIB_BRANCH),)
	@$(BLOOD_LIB)/scripts/branch.sh $(LIB_BRANCH) $(LIB_FORCE)
endif

libs: libs-here ## The Blood libraries, from ../blood_lib. LIB_BRANCH=<name> puts it on that branch first
	@$(BLOOD_LIB)/scripts/setup.sh . quiet
	@$(BLOOD_LIB)/scripts/use.sh .
	@# A new checkout does not have the packages of package.lock yet.
	@[ ! -e package.lock ] || [ target/.fetched -nt package.lock ] || { mkdir -p target && $(HOME)/.local/blood/blood pkg fetch && touch target/.fetched; } || echo "after a change of what the packages need: blood pkg lock"

libs-update: ## The newest blood_lib, with lab
	@lab repo pull blood_code/blood_lib

libs-check: ## Fail when lib/ is not what blood_lib has committed
	@$(BLOOD_LIB)/scripts/use.sh . check

libs-pushed: ## Fail when blood_lib has work that is not pushed; `make push` asks this first
	@$(BLOOD_LIB)/scripts/use.sh . pushed
