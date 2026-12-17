#!/bin/bash
# SPDX-License-Identifier: BSD-2-Clause
#
# Copyright (C) 2026 Christopher Hoover
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions
# are met:
# 1. Redistributions of source code must retain the above copyright
#    notice, this list of conditions and the following disclaimer.
# 2. Redistributions in binary form must reproduce the above copyright
#    notice, this list of conditions and the following disclaimer in the
#    documentation and/or other materials provided with the distribution.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
# ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE
# LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
# CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
# SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
# INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
# CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
# ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.

# Builds everything from a clone and runs the testsuite.  "build.sh help"
# prints the usage, below.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
readonly ROOT

# RTEMS Source Builder: tag 6.3 (notes/rtems/build.md).
readonly RSB_URL='https://gitlab.rtems.org/rtems/tools/rtems-source-builder.git'
readonly RSB_COMMIT='10b4e2fa2358c884a086840e5a14f8ffafbb29d2'
readonly RSB_BUILD_SET='6/rtems-m68k'
readonly RSB_DIR="${ROOT}/rsb"

readonly RUNNER_CRATE='mc683xx-run'
readonly RUNNER_VERSION='0.9.2'
readonly RUNNER_ROOT="${ROOT}/runner"

usage() {
  cat <<END
Usage: build.sh COMMAND [ARGUMENT...]

  toolchain     clone RTEMS Source Builder into rsb/ if absent, and build
                and install the m68k-rtems6 toolchain, if not already built
  runner        install ${RUNNER_CRATE} ${RUNNER_VERSION} into runner/
  rtems         build both gen68331 configurations, polled then
                interrupt-driven, and install the second
  test [ARG...] run harness/run-tests.py with the arguments given
  all [ARG...]  the four above, in order; the arguments go to test
  toolchain-id  print a name for the toolchain that changes when the
                toolchain does (CI's cache key)

Environment, all optional:
  RTEMS_TOOLCHAIN  the toolchain's prefix (default: toolchain/)
  RTEMS_SOURCE     the RTEMS source tree (default: rtems/, the submodule)
  RTEMS_BUILD      the gen68331 build tree, which test uses; rtems
                   always builds in the source tree's build/
  MC683XX_RUN      the runner that test uses (default:
                   runner/bin/${RUNNER_CRATE})
  JOBS             parallel build jobs (default: one per CPU)

On Ubuntu 26.04 the toolchain needs these packages:
  bison build-essential bzip2 flex git libncurses-dev pkg-config
  python3-dev texinfo unzip xz-utils zlib1g-dev
The runner needs cargo, with Rust 1.99 or later.
END
}

die() {
  echo "build.sh: $*" >&2
  exit 1
}

#######################################
# Says whether the prefix holds the toolchain that RSB_COMMIT builds.
# RSB installs a report for each package, which names RSB's commit.
#######################################
toolchain_is_built() {
  local package
  [[ -x "${RTEMS_TOOLCHAIN}/bin/m68k-rtems6-gcc" ]] || return 1
  for package in m68k-rtems6-binutils m68k-rtems6-gcc rtems-tools; do
    grep -qsF "Commit: ${RSB_COMMIT}" \
      "${RTEMS_TOOLCHAIN}/share/rtems/rsb/${package}"-*.txt || return 1
  done
}

toolchain_id() {
  echo "rsb-${RSB_COMMIT}-${RSB_BUILD_SET//\//-}"
}

build_toolchain() {
  local head
  if toolchain_is_built; then
    echo "toolchain: already built in ${RTEMS_TOOLCHAIN}"
    return
  fi
  if [[ -e "${RTEMS_TOOLCHAIN}/bin/m68k-rtems6-gcc" ]]; then
    die "${RTEMS_TOOLCHAIN} holds another or an incomplete toolchain;" \
      "move it away first"
  fi
  if [[ ! -e "${RSB_DIR}" ]]; then
    git clone --no-checkout "${RSB_URL}" "${RSB_DIR}"
    git -C "${RSB_DIR}" checkout --quiet --detach "${RSB_COMMIT}"
  fi
  # --git-dir, so that git does not fall back to this repo's own HEAD.
  head="$(git --git-dir="${RSB_DIR}/.git" rev-parse HEAD)"
  if [[ "${head}" != "${RSB_COMMIT}" ]]; then
    die "${RSB_DIR} is at ${head}, not ${RSB_COMMIT}"
  fi
  mkdir -p "${ROOT}/logs"
  (
    cd "${RSB_DIR}/rtems"
    ../source-builder/sb-set-builder \
      --prefix="${RTEMS_TOOLCHAIN}" \
      --log="${ROOT}/logs/rsb-m68k.log" \
      --jobs="${JOBS}" \
      "${RSB_BUILD_SET}"
  )
  toolchain_is_built || die "RSB finished, but the toolchain is incomplete"
}

install_runner() {
  local runner="${RUNNER_ROOT}/bin/${RUNNER_CRATE}"
  if [[ -x "${runner}" \
      && "$("${runner}" --version)" == "${RUNNER_CRATE} ${RUNNER_VERSION}" ]]
  then
    echo "runner: already installed, ${runner}"
    return
  fi
  # --force replaces another version, or one installed with --no-track.
  cargo install --locked --force --version "${RUNNER_VERSION}" \
    --root "${RUNNER_ROOT}" "${RUNNER_CRATE}"
}

build_rtems() {
  toolchain_is_built \
    || die "no toolchain in ${RTEMS_TOOLCHAIN}; run build.sh toolchain"
  [[ -x "${RTEMS_SOURCE}/waf" ]] \
    || die "no RTEMS in ${RTEMS_SOURCE}; run git submodule update --init"
  (
    export PATH="${RTEMS_TOOLCHAIN}/bin:${PATH}"
    cd "${RTEMS_SOURCE}"
    # The polled build comes first: waf remembers the last one configured.
    ./waf configure --prefix="${RTEMS_TOOLCHAIN}" \
      --out="${ROOT}/harness/rx/build-polled" \
      --rtems-config="${ROOT}/harness/rx/config-polled.ini"
    ./waf
    ./waf configure --prefix="${RTEMS_TOOLCHAIN}" \
      --rtems-config="${ROOT}/harness/config.ini"
    ./waf
    ./waf install
  )
}

run_tests() {
  "${ROOT}/harness/run-tests.py" "$@"
}

main() {
  local command="${1:-help}"
  shift || true

  # Absolute, since the builds run in other directories, and exported for
  # run-tests.py and the Makefiles.  waf reads JOBS itself.
  RTEMS_TOOLCHAIN="$(realpath -m "${RTEMS_TOOLCHAIN:-${ROOT}/toolchain}")"
  RTEMS_SOURCE="$(realpath -m "${RTEMS_SOURCE:-${ROOT}/rtems}")"
  JOBS="${JOBS:-$(nproc)}"
  export RTEMS_TOOLCHAIN RTEMS_SOURCE JOBS

  case "${command}" in
    all | test) ;;
    *) (($# == 0)) || die "${command} takes no arguments" ;;
  esac
  case "${command}" in
    toolchain) build_toolchain ;;
    runner) install_runner ;;
    rtems) build_rtems ;;
    test) run_tests "$@" ;;
    all)
      build_toolchain
      install_runner
      build_rtems
      run_tests "$@"
      ;;
    toolchain-id) toolchain_id ;;
    help | -h | --help) usage ;;
    *)
      usage >&2
      exit 2
      ;;
  esac
}

main "$@"
