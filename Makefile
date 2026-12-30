# Standard Makefile for a Hero service in Blood, version 7. `make` shows what it can do.
#
# This file is THE SAME in every Blood repo: do not change it here. What is special for this repo
# goes in repo.mk. Source: skill blood_makefile, blood_skills. The targets have the names of the
# Hero one (skill one_binary_makefile); that one builds with lab and cargo, which cannot build Blood.

.DEFAULT_GOAL := help
-include repo.mk
# The shared libraries, from ../blood_lib into lib/: libs, libs-check, libs-pushed (skill blood_lib).
include lib.mk

# --- what this repo is (repo.mk may set these) -------------------------------
# NAME: the service. PKG: its Blood package. DIR: the folder of that package.
# CONTRACT: the folder in services/, when the service has the contract of a Rust one with another name.
NAME     ?= $(notdir $(patsubst %/,%,$(firstword $(wildcard services/*/))))
DIR      ?= server
PKG      ?= $(shell sed -n 's/^ *name: "\([^"]*\)".*/\1/p' $(DIR)/package.blood | head -1)
ROOT     ?= $(PKG)
CONTRACT ?= $(NAME)
SCHEMAS  ?= services/$(CONTRACT)/oschemas
INTEGRATION_CMD ?= $(if $(wildcard integration_test/run.sh),integration_test/run.sh,echo "$(NAME) has no integration_test/run.sh")
COMPAT_CMD      ?= $(if $(wildcard compatibility_test/run.sh),compatibility_test/run.sh,echo "$(NAME) has no compatibility_test/run.sh")

# --- what the caller may choose ----------------------------------------------
FILTER ?=
LINES  ?= 100
M      ?=

# With $(BLOOD), its full path: the make of macOS (3.81) looks for a plain name in the PATH it began with.
BLOOD   ?= $(or $(shell command -v blood),$(HOME)/.local/blood/blood)
export PATH := $(dir $(BLOOD)):$(PATH)
ifeq ($(shell command -v clang >/dev/null 2>&1 || echo no),no)
  ifneq ($(wildcard $(HOME)/.local/blood-ui/bin/ui-clang),)
    export BLOOD_CC ?= $(HOME)/.local/blood-ui/bin/ui-clang
  endif
endif
BIN     := $(or $(PATH_BIN),$(HOME)/hero/bin)
OSCHEMA_REPO ?= $(HOME)/hero/code/blood_oschema
OSCHEMA := $(OSCHEMA_REPO)/target/bin/oschema
# The commit goes in only when all is committed: another name would be a lie.
COMMIT  := $(shell [ -z "$$(git status --porcelain 2>/dev/null)" ] && git rev-parse HEAD 2>/dev/null)

.PHONY: help gen gen-check stamp build release install lint check test test-integration \
        test-compat test-all run run-fg start stop restart status logs info push

help: ## Show this list
	@echo "$(NAME): $$(sed -n 's/^description *= *"\(.*\)"/\1/p' hero_repo.toml 2>/dev/null | head -1)"
	@awk 'BEGIN {FS = ":.*## "} \
	  /^##@ / {printf "\n%s\n", substr($$0, 5)} \
	  /^[a-z][a-z0-9-]*:.*## / {printf "  make %-17s %s\n", $$1, $$2}' $(MAKEFILE_LIST)
	@echo ""
	@echo "Options: FILTER=<test>  LINES=<n>  M='<message>'"

##@ Build
gen: libs stamp ## Write gen/ from the oschemas; says what you have to add
	@$(MAKE) --no-print-directory -C $(OSCHEMA_REPO) generator >/dev/null
	@$(OSCHEMA) gen $(SCHEMAS) $(CONTRACT) $(DIR) $(PKG)
	@# All of services/CONTRACT goes in the program, when package.blood asks for it (skill blood_one_binary).
	@! grep -qs hero_carried $(DIR)/package.blood || $(OSCHEMA) meta services/$(CONTRACT) $(CONTRACT) $(DIR) $(PKG) "$(COMMIT)"

stamp:
	@mkdir -p target
	@printf '/// Written by make: empty when something was not committed.\nnamespace $(PKG)\n\npub const COMMIT: str = "$(COMMIT)"\n' > target/stamp.new
	@cmp -s target/stamp.new $(DIR)/stamp.blood || cp target/stamp.new $(DIR)/stamp.blood

build: gen ## The one binary, for debug: builds fast
	@$(BLOOD) build --dev $(ROOT).main -o target/$(NAME)

release: gen ## The one binary, optimized
	@$(BLOOD) build $(ROOT).main -o target/$(NAME)

install: release ## Build and put it in ~/hero/bin
	@# A new file, then a rename: macOS stops a program whose file is written over while it runs.
	@mkdir -p $(BIN) && cp target/$(NAME) $(BIN)/$(NAME).new && mv -f $(BIN)/$(NAME).new $(BIN)/$(NAME)

##@ Check and test
gen-check: libs ## Fails when gen/ or lib/ is not what it was made from
	@$(OSCHEMA) check $(SCHEMAS) $(CONTRACT) $(DIR) $(PKG)
	@$(MAKE) --no-print-directory libs-check

lint: gen ## What the linter says of our own code
	@out=$$(blood lint 2>&1 | grep -E "lint\[" | grep -vE "^(lib/|.*/gen/)" || true); [ -z "$$out" ] || { echo "$$out"; exit 1; }

check: gen gen-check lint test ## What must be good before a push
	@$(BLOOD) check

test: gen ## Unit tests: they need no running service
	@$(BLOOD) test $(if $(FILTER),-k "$(FILTER)")

test-integration: ## Against the service that runs here (first: make run)
	@$(INTEGRATION_CMD)

test-compat: ## Blood and Rust: the same answers
	@$(COMPAT_CMD)

test-all: check test-integration test-compat ## All of them

##@ Run
run: install ## Build, install and restart it
	@$(BIN)/$(NAME) --restart

run-fg: ## Run the installed binary here, in the foreground (first: make stop)
	@$(BIN)/$(NAME) --server

start: ## Start it, through hero_proc
stop: ## Stop it
restart: ## Stop and start it
status: ## Does it run?
info: ## What the installed binary says it is
start stop restart status info:
	@$(BIN)/$(NAME) --$@

logs: ## The last LINES lines
	@$(BIN)/$(NAME) --logs -n $(LINES)

##@ Repo
push: libs ## Commit all and push this branch: make push M='why'. Push blood_lib first
	$(if $(M),@$(MAKE) --no-print-directory libs-pushed)
	$(if $(M),lab repo push -m "$(M)" --no-dependents,$(error say why: make push M='...'))
