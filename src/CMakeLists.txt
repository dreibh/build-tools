# ===========================================================================
#                ____        _ _     _     _____           _
#               | __ ) _   _(_) | __| |   |_   _|__   ___ | |___
#               |  _ \| | | | | |/ _` |_____| |/ _ \ / _ \| / __|
#               | |_) | |_| | | | (_| |_____| | (_) | (_) | \__ \
#               |____/ \__,_|_|_|\__,_|     |_|\___/ \___/|_|___/
#
#                              --- Build-Tools ---
#                    https://www.nntb.no/~dreibh/build-tools/
# ===========================================================================
#
# Build-Tools
# Copyright (C) 2017-2027 by Thomas Dreibholz
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.
#
# Contact: thomas.dreibholz@gmail.com


#############################################################################
#### BUILD-TOOL                                                          ####
#############################################################################

IF (WITH_BUILD_TOOL)
   CONFIGURE_FILE(build-tool build-tool.versioned @ONLY)
   SET_PROPERTY(DIRECTORY APPEND PROPERTY ADDITIONAL_CLEAN_FILES build-tool.versioned)
   INSTALL(PROGRAMS    ${CMAKE_CURRENT_BINARY_DIR}/build-tool.versioned
           DESTINATION ${CMAKE_INSTALL_BINDIR}
           RENAME      build-tool)
   INSTALL(FILES       build-tool.1 DESTINATION ${CMAKE_INSTALL_MANDIR}/man1)
   INSTALL(FILES       build-tool.bash-completion
           DESTINATION ${CMAKE_INSTALL_DATADIR}/bash-completion/completions
           RENAME      build-tool)

   CONFIGURE_FILE(make-ppa make-ppa.versioned @ONLY)
   SET_PROPERTY(DIRECTORY APPEND PROPERTY ADDITIONAL_CLEAN_FILES make-ppa.versioned)
   INSTALL(PROGRAMS    ${CMAKE_CURRENT_BINARY_DIR}/make-ppa.versioned
           DESTINATION ${CMAKE_INSTALL_BINDIR}
           RENAME      make-ppa)
   INSTALL(FILES       make-ppa.1 DESTINATION ${CMAKE_INSTALL_MANDIR}/man1)
   INSTALL(FILES       make-ppa.bash-completion
           DESTINATION ${CMAKE_INSTALL_DATADIR}/bash-completion/completions
           RENAME      make-ppa)

   INSTALL(FILES pbuilderrc DESTINATION ${CMAKE_INSTALL_DATADIR}/build-tools)
ENDIF()


#############################################################################
#### VERSION-BUMP                                                        ####
#############################################################################

IF (WITH_VERSION_BUMP)
   CONFIGURE_FILE(version-bump version-bump.versioned @ONLY)
   SET_PROPERTY(DIRECTORY APPEND PROPERTY ADDITIONAL_CLEAN_FILES version-bump.versioned)
   INSTALL(PROGRAMS    ${CMAKE_CURRENT_BINARY_DIR}/version-bump.versioned
           DESTINATION ${CMAKE_INSTALL_BINDIR}
           RENAME      version-bump)
   INSTALL(FILES       version-bump.1 DESTINATION ${CMAKE_INSTALL_MANDIR}/man1)
   INSTALL(FILES       version-bump.bash-completion
           DESTINATION ${CMAKE_INSTALL_DATADIR}/bash-completion/completions
           RENAME      version-bump)
ENDIF()


#############################################################################
#### MANPAGE-TOOLS                                                       ####
#############################################################################

IF (WITH_MANPAGE_TOOLS)
   CONFIGURE_FILE(options-from-manpage options-from-manpage.versioned @ONLY)
   SET_PROPERTY(DIRECTORY APPEND PROPERTY ADDITIONAL_CLEAN_FILES options-from-manpage.versioned)
   INSTALL(PROGRAMS    ${CMAKE_CURRENT_BINARY_DIR}/options-from-manpage.versioned
           DESTINATION ${CMAKE_INSTALL_BINDIR}
           RENAME      options-from-manpage)
   INSTALL(FILES       options-from-manpage.1 DESTINATION ${CMAKE_INSTALL_MANDIR}/man1)
   INSTALL(FILES       options-from-manpage.bash-completion
           DESTINATION ${CMAKE_INSTALL_DATADIR}/bash-completion/completions
           RENAME      options-from-manpage)

   CONFIGURE_FILE(update-usage-from-manpage update-usage-from-manpage.versioned @ONLY)
   SET_PROPERTY(DIRECTORY APPEND PROPERTY ADDITIONAL_CLEAN_FILES update-usage-from-manpage.versioned)
   INSTALL(PROGRAMS    ${CMAKE_CURRENT_BINARY_DIR}/update-usage-from-manpage.versioned
           DESTINATION ${CMAKE_INSTALL_BINDIR}
           RENAME      update-usage-from-manpage)
   INSTALL(FILES       update-usage-from-manpage.1 DESTINATION ${CMAKE_INSTALL_MANDIR}/man1)
   INSTALL(FILES       update-usage-from-manpage.bash-completion
           DESTINATION ${CMAKE_INSTALL_DATADIR}/bash-completion/completions
           RENAME      update-usage-from-manpage)

   CONFIGURE_FILE(check-manpage check-manpage.versioned @ONLY)
   SET_PROPERTY(DIRECTORY APPEND PROPERTY ADDITIONAL_CLEAN_FILES check-manpage.versioned)
   INSTALL(PROGRAMS    ${CMAKE_CURRENT_BINARY_DIR}/check-manpage.versioned
           DESTINATION ${CMAKE_INSTALL_BINDIR}
           RENAME      check-manpage)
   INSTALL(FILES       check-manpage.1 DESTINATION ${CMAKE_INSTALL_MANDIR}/man1)
   INSTALL(FILES       check-manpage.bash-completion
           DESTINATION ${CMAKE_INSTALL_DATADIR}/bash-completion/completions
           RENAME      check-manpage)

   CONFIGURE_FILE(update-manpage-date update-manpage-date.versioned @ONLY)
   SET_PROPERTY(DIRECTORY APPEND PROPERTY ADDITIONAL_CLEAN_FILES update-manpage-date.versioned)
   INSTALL(PROGRAMS    ${CMAKE_CURRENT_BINARY_DIR}/update-manpage-date.versioned
           DESTINATION ${CMAKE_INSTALL_BINDIR}
           RENAME      update-manpage-date)
   INSTALL(FILES       update-manpage-date.1 DESTINATION ${CMAKE_INSTALL_MANDIR}/man1)
   INSTALL(FILES       update-manpage-date.bash-completion
           DESTINATION ${CMAKE_INSTALL_DATADIR}/bash-completion/completions
           RENAME      update-manpage-date)
ENDIF()


#############################################################################
#### SOURCE-TOOLS                                                        ####
#############################################################################

IF (WITH_SOURCE_TOOLS)
   CONFIGURE_FILE(run-cmake-lint run-cmake-lint.versioned @ONLY)
   SET_PROPERTY(DIRECTORY APPEND PROPERTY ADDITIONAL_CLEAN_FILES run-cmake-lint.versioned)
   INSTALL(PROGRAMS    ${CMAKE_CURRENT_BINARY_DIR}/run-cmake-lint.versioned
           DESTINATION ${CMAKE_INSTALL_BINDIR}
           RENAME      run-cmake-lint)
   INSTALL(FILES       run-cmake-lint.1 DESTINATION ${CMAKE_INSTALL_MANDIR}/man1)
   INSTALL(FILES       run-cmake-lint.bash-completion
           DESTINATION ${CMAKE_INSTALL_DATADIR}/bash-completion/completions
           RENAME      run-cmake-lint)

   CONFIGURE_FILE(run-mypy run-mypy.versioned @ONLY)
   SET_PROPERTY(DIRECTORY APPEND PROPERTY ADDITIONAL_CLEAN_FILES run-mypy.versioned)
   INSTALL(PROGRAMS    ${CMAKE_CURRENT_BINARY_DIR}/run-mypy.versioned
           DESTINATION ${CMAKE_INSTALL_BINDIR}
           RENAME      run-mypy)
   INSTALL(FILES       run-mypy.1 DESTINATION ${CMAKE_INSTALL_MANDIR}/man1)
   INSTALL(FILES       run-mypy.bash-completion
           DESTINATION ${CMAKE_INSTALL_DATADIR}/bash-completion/completions
           RENAME      run-mypy)

   CONFIGURE_FILE(run-shellcheck run-shellcheck.versioned @ONLY)
   SET_PROPERTY(DIRECTORY APPEND PROPERTY ADDITIONAL_CLEAN_FILES run-shellcheck.versioned)
   INSTALL(PROGRAMS    ${CMAKE_CURRENT_BINARY_DIR}/run-shellcheck.versioned
           DESTINATION ${CMAKE_INSTALL_BINDIR}
           RENAME      run-shellcheck)
   INSTALL(FILES       run-shellcheck.1 DESTINATION ${CMAKE_INSTALL_MANDIR}/man1)
   INSTALL(FILES       run-shellcheck.bash-completion
           DESTINATION ${CMAKE_INSTALL_DATADIR}/bash-completion/completions
           RENAME      run-shellcheck)

   CONFIGURE_FILE(shebangfix shebangfix.versioned @ONLY)
   SET_PROPERTY(DIRECTORY APPEND PROPERTY ADDITIONAL_CLEAN_FILES shebangfix.versioned)
   INSTALL(PROGRAMS    ${CMAKE_CURRENT_BINARY_DIR}/shebangfix.versioned
           DESTINATION ${CMAKE_INSTALL_BINDIR}
           RENAME      shebangfix)
   INSTALL(FILES       shebangfix.1 DESTINATION ${CMAKE_INSTALL_MANDIR}/man1)
   INSTALL(FILES       shebangfix.bash-completion
           DESTINATION ${CMAKE_INSTALL_DATADIR}/bash-completion/completions
           RENAME      shebangfix)

   IF (CMAKE_SYSTEM_NAME MATCHES "FreeBSD")
      CONFIGURE_FILE(update-freebsd-port update-freebsd-port.versioned @ONLY)
      SET_PROPERTY(DIRECTORY APPEND PROPERTY ADDITIONAL_CLEAN_FILES update-freebsd-port.versioned)
      INSTALL(PROGRAMS    ${CMAKE_CURRENT_BINARY_DIR}/update-freebsd-port.versioned
              DESTINATION ${CMAKE_INSTALL_BINDIR}
              RENAME      update-freebsd-port)
      INSTALL(FILES       update-freebsd-port.1 DESTINATION ${CMAKE_INSTALL_MANDIR}/man1)
      INSTALL(FILES       update-freebsd-port.bash-completion
              DESTINATION ${CMAKE_INSTALL_DATADIR}/bash-completion/completions
              RENAME      update-freebsd-port)
   ENDIF()

   IF (CMAKE_SYSTEM_NAME MATCHES "NetBSD")
      CONFIGURE_FILE(update-netbsd-port update-netbsd-port.versioned @ONLY)
      SET_PROPERTY(DIRECTORY APPEND PROPERTY ADDITIONAL_CLEAN_FILES update-netbsd-port.versioned)
      INSTALL(PROGRAMS    ${CMAKE_CURRENT_BINARY_DIR}/update-netbsd-port.versioned
              DESTINATION ${CMAKE_INSTALL_BINDIR}
              RENAME      update-netbsd-port)
      INSTALL(FILES       update-netbsd-port.1 DESTINATION ${CMAKE_INSTALL_MANDIR}/man1)
      INSTALL(FILES       update-netbsd-port.bash-completion
              DESTINATION ${CMAKE_INSTALL_DATADIR}/bash-completion/completions
              RENAME      update-netbsd-port)
   ENDIF()
ENDIF()
