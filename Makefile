CC := gcc-14
GCOV := gcov-14
GCOVR := gcovr
CFLAGS := -std=c11 -Wall -Wextra -Werror -I../Src --coverage -fcondition-coverage
CPPCHECK ?= cppcheck
CPPCHECK_FLAGS := --enable=warning,style,performance,portability --error-exitcode=1
COVERAGE_TARGET ?= 80
MISRA_SUPPRESS := --suppress=misra-c2012-8.7


BUILD_DIR := Reports/cov_build
HTML_DIR := Reports/html_report
MISRA_DIR := Reports/misra_report
TRACE_DIR := Reports/traceability_report
SRCS := Src/safety.c
HEADERS := Src/safety.h 
TESTS := Tests/test_s.c
TARGET := $(BUILD_DIR)/test_s

.PHONY: all test gcov html coverage misra traceability open check clean

all: html misra

$(TARGET): $(SRCS) $(TESTS) $(HEADERS) | $(BUILD_DIR)
	$(CC) $(CFLAGS) $(SRCS) $(TESTS) -o $(TARGET)


$(BUILD_DIR) $(HTML_DIR) $(MISRA_DIR) $(TRACE_DIR):
	mkdir -p $@

test: $(TARGET)
	$(TARGET)

gcov: test
	$(GCOV) --condition $(BUILD_DIR)/test_s-safety $(BUILD_DIR)/test_s-test_s
	mv *gcov $(BUILD_DIR)/

html: gcov $(HTML_DIR)
	$(GCOVR) --gcov-executable $(GCOV) \
		--root . \
		--filter 'Src/|Tests/' \
		--html-details $(HTML_DIR)/index.html \
		$(BUILD_DIR)

coverage: html
	$(GCOVR) --gcov-executable $(GCOV) \
		--root . \
		--filter 'Src/' \
		--fail-under-line $(COVERAGE_TARGET) \
		--fail-under-branch $(COVERAGE_TARGET) \
		$(BUILD_DIR)

misra : $(MISRA_DIR)
	$(CPPCHECK) --std=c11 $(CPPCHECK_FLAGS) $(MISRA_SUPPRESS) --addon=misra \
		--output-file=$(MISRA_DIR)/cppcheck_all.txt Src/ \
		|| { cat $(MISRA_DIR)/cppcheck_all.txt; exit 1; }
	cat $(MISRA_DIR)/cppcheck_all.txt

traceability : | $(TRACE_DIR)
	python3 Tools/generate_traceability.py


open: html misra traceability
	open $(HTML_DIR)/index.html
	open $(MISRA_DIR)/cppcheck_all.txt
	open $(TRACE_DIR)/traceability.html



check:
	$(CPPCHECK) $(CPPCHECK_FLAGS) $(SRCS) $(HEADERS) $(TESTS)

clean:
	rm -rf $(BUILD_DIR) $(HTML_DIR) $(MISRA_DIR) $(TRACE_DIR) traceability.md