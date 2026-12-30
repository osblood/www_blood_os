# www_blood_os: it has only the domain `http` of the library webrpc, and its pages and files are packed
# into the program first. See scripts/oschema.sh.
NAME     = www_blood_os
CONTRACT = www_blood_os
override OSCHEMA = scripts/oschema.sh

##@ www_blood_os
.PHONY: export manual
export: release ## Write the whole site as files in target/site, to look at it without a proxy
	@rm -rf target/site && target/$(NAME) export target/site

manual: ## Take the newest manual from ../blood_home. Commit it by itself
	@cp ../blood_home/ebook/hero_in_blood-ebook.html server/assets/manual.html
