# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.9.1](https://github.com/csmarshall/gluetun-monitor/compare/v2.9.0...v2.9.1) (2026-12-29)


### Fixed

* **deps:** rebuild on updated python:3.14-slim base (sha256:6d1ef73b35eb9aa9e2e268517bc82e2e8ec7a74dbac397b46c70b020331084d0) ([6f5762f](https://github.com/csmarshall/gluetun-monitor/commit/6f5762f318f0bda5e8090a693e5a960da4b1c0af))
* **deps:** rebuild on updated python:3.14-slim base (sha256:f184ac0582d6fbb935f7398493e0e2dc0a378afb0ee0ce9fe9cf42529e419f76) ([9536a08](https://github.com/csmarshall/gluetun-monitor/commit/9536a087998da142ea0dfa8be940ded18970e17f))


### Dependencies

* bump mypy from 2.4.1 to 2.5.0 ([#231](https://github.com/csmarshall/gluetun-monitor/issues/231)) ([2e8e20e](https://github.com/csmarshall/gluetun-monitor/commit/2e8e20e4a7335be79ea000608a5f6e36e427da22))
* bump ruff from 0.17.7 to 0.17.8 ([#232](https://github.com/csmarshall/gluetun-monitor/issues/232)) ([a67c3ab](https://github.com/csmarshall/gluetun-monitor/commit/a67c3abc1d45ef22f01e8941839414a4b67e2b28))


### CI / tooling

* bump googleapis/release-please-action from 5.0.2 to 5.0.3 ([#230](https://github.com/csmarshall/gluetun-monitor/issues/230)) ([a1cc019](https://github.com/csmarshall/gluetun-monitor/commit/a1cc019744fe87012b5a7c1d7d40e8701e06794b))
* bump googleapis/release-please-action from 5.0.3 to 5.0.4 ([#234](https://github.com/csmarshall/gluetun-monitor/issues/234)) ([b85ba75](https://github.com/csmarshall/gluetun-monitor/commit/b85ba7501442505361af42ec3efd76d353154a66))

## [2.9.0](https://github.com/csmarshall/gluetun-monitor/compare/v2.8.0...v2.9.0) (2026-12-17)


### Added

* **monitor:** back off gluetun restarts caused by a persistent app-check breach ([#223](https://github.com/csmarshall/gluetun-monitor/issues/223)) ([#226](https://github.com/csmarshall/gluetun-monitor/issues/226)) ([6ee0dea](https://github.com/csmarshall/gluetun-monitor/commit/6ee0dea43164e56c8b76c4949b651b857493246e))


### Fixed

* **monitor:** hold gluetun-unrecovered while an app-check rule is still failing ([#223](https://github.com/csmarshall/gluetun-monitor/issues/223)) ([#224](https://github.com/csmarshall/gluetun-monitor/issues/224)) ([4b2eec3](https://github.com/csmarshall/gluetun-monitor/commit/4b2eec39098c362501c455c656a572c0664438b2))

## [2.8.0](https://github.com/csmarshall/gluetun-monitor/compare/v2.7.5...v2.8.0) (2026-12-16)


### Added

* **app-check:** optional response-body match ([#176](https://github.com/csmarshall/gluetun-monitor/issues/176)) ([#221](https://github.com/csmarshall/gluetun-monitor/issues/221)) ([0325f8f](https://github.com/csmarshall/gluetun-monitor/commit/0325f8fe2c74881ea09ecd6a6a8e3f844573268e))


### Fixed

* **deps:** rebuild on updated python:3.14-slim base (sha256:03d49e06b761277805c529646a538515c22d7b1e2240fc62b704b0e027a2ae2e) ([d8a08c1](https://github.com/csmarshall/gluetun-monitor/commit/d8a08c1dbf7ef1d91d82e50684eb84bf24344666))
* **deps:** upgrade locked certifi, urllib3, oauthlib past known advisories; audit the lock in CI ([#214](https://github.com/csmarshall/gluetun-monitor/issues/214)) ([#220](https://github.com/csmarshall/gluetun-monitor/issues/220)) ([9acb840](https://github.com/csmarshall/gluetun-monitor/commit/9acb84051e0e0e160f86f782a9538ed80a690385))


### Dependencies

* bump apprise from 1.13.1 to 2.3.0 ([#213](https://github.com/csmarshall/gluetun-monitor/issues/213)) ([764b0dc](https://github.com/csmarshall/gluetun-monitor/commit/764b0dc0a246a8694d327698a44ed0760ca33713))
* bump apprise from 2.3.0 to 2.4.0 ([#219](https://github.com/csmarshall/gluetun-monitor/issues/219)) ([eadd39c](https://github.com/csmarshall/gluetun-monitor/commit/eadd39cc8e753d054afa2dafce5c7d09ec43ca54))
* bump ruff from 0.17.6 to 0.17.7 ([#218](https://github.com/csmarshall/gluetun-monitor/issues/218)) ([f26666c](https://github.com/csmarshall/gluetun-monitor/commit/f26666c209a3ec54892573721953ba272a88360e))


### CI / tooling

* bump googleapis/release-please-action from 5.0.0 to 5.0.2 ([#217](https://github.com/csmarshall/gluetun-monitor/issues/217)) ([9bdef15](https://github.com/csmarshall/gluetun-monitor/commit/9bdef1551d1c3d026f6a6352d02789d743fe1be3))
* fix SC2337 grep -q pipe races in the legacy script ([#215](https://github.com/csmarshall/gluetun-monitor/issues/215)) ([0a1b3e9](https://github.com/csmarshall/gluetun-monitor/commit/0a1b3e97e6a85d92d41b7d9dd1e6ce6d0308b87a))
* regenerate requirements.lock on Dependabot runtime-dep PRs ([#165](https://github.com/csmarshall/gluetun-monitor/issues/165)) ([#222](https://github.com/csmarshall/gluetun-monitor/issues/222)) ([869799e](https://github.com/csmarshall/gluetun-monitor/commit/869799ec9d7672391995cdcb41f7cc7605c32f39))

## [2.7.5](https://github.com/csmarshall/gluetun-monitor/compare/v2.7.4...v2.7.5) (2026-11-30)


### Fixed

* **deps:** rebuild on updated python:3.14-slim base (sha256:9aaa474097d094040649f2162a627c0049b408f52138d980916788d80f04802f) ([2636bc3](https://github.com/csmarshall/gluetun-monitor/commit/2636bc32e5292358b2a1e7d55a59b5dcf0026752))
* **deps:** rebuild on updated python:3.14-slim base (sha256:f57c4c23b985d95deea5bc5249e2f9c8a512b4cc9d5d3fd31900cbd2f5f0a604) ([2c0115b](https://github.com/csmarshall/gluetun-monitor/commit/2c0115ba3fa5a25caecba4bb4f3ac1f843f8687c))


### Dependencies

* bump mypy from 2.4.0 to 2.4.1 ([#205](https://github.com/csmarshall/gluetun-monitor/issues/205)) ([be496c7](https://github.com/csmarshall/gluetun-monitor/commit/be496c7c63521c237a9dc8de14502103934e4d96))
* bump pytest from 9.1.1 to 9.2.0 ([#202](https://github.com/csmarshall/gluetun-monitor/issues/202)) ([856e295](https://github.com/csmarshall/gluetun-monitor/commit/856e2951b4b9cd65253a54afa7859d55eb92e2ee))
* bump ruff from 0.17.2 to 0.17.3 ([#203](https://github.com/csmarshall/gluetun-monitor/issues/203)) ([eec672a](https://github.com/csmarshall/gluetun-monitor/commit/eec672ae35b3dbdff1a5d947f6d91a9b49341812))
* bump ruff from 0.17.3 to 0.17.4 ([#207](https://github.com/csmarshall/gluetun-monitor/issues/207)) ([7b1e6a6](https://github.com/csmarshall/gluetun-monitor/commit/7b1e6a6a2f1f8bba083555f1b6e22b6dfac07001))
* bump ruff from 0.17.4 to 0.17.5 ([#209](https://github.com/csmarshall/gluetun-monitor/issues/209)) ([3ad6cc6](https://github.com/csmarshall/gluetun-monitor/commit/3ad6cc6a44ec4ab831c84089477ac45f40f98608))
* bump ruff from 0.17.5 to 0.17.6 ([#211](https://github.com/csmarshall/gluetun-monitor/issues/211)) ([ad86151](https://github.com/csmarshall/gluetun-monitor/commit/ad86151707eddc715609273d1daceb9bb26d7079))


### CI / tooling

* bump docker/login-action from 4.7.0 to 4.8.0 ([#206](https://github.com/csmarshall/gluetun-monitor/issues/206)) ([3ae2345](https://github.com/csmarshall/gluetun-monitor/commit/3ae2345e2660ee4c01d755208284fd898b78359b))

## [2.7.4](https://github.com/csmarshall/gluetun-monitor/compare/v2.7.3...v2.7.4) (2026-11-02)


### Fixed

* **deps:** rebuild on updated python:3.14-slim base (sha256:cd89c30eda26ee911a4611b18680086e0ea42e6f5f8cbe653d07fa7958c9cec8) ([9c24dfa](https://github.com/csmarshall/gluetun-monitor/commit/9c24dfa1da7825ed0fd3abe5b900c9b119c550cc))


### Dependencies

* bump ruff from 0.17.1 to 0.17.2 ([#200](https://github.com/csmarshall/gluetun-monitor/issues/200)) ([e88fa25](https://github.com/csmarshall/gluetun-monitor/commit/e88fa258dd57dfb66ff79eb76da45ddc0621b845))


### CI / tooling

* bump actions/setup-python from 7.0.0 to 7.1.0 ([#198](https://github.com/csmarshall/gluetun-monitor/issues/198)) ([18c5cc2](https://github.com/csmarshall/gluetun-monitor/commit/18c5cc2455dcacb892a5beba176ba93e44b735d6))
* bump docker/login-action from 4.6.0 to 4.7.0 ([#199](https://github.com/csmarshall/gluetun-monitor/issues/199)) ([6785367](https://github.com/csmarshall/gluetun-monitor/commit/67853676bb4356bf0485ac6b8f008142abcb44fd))

## [2.7.3](https://github.com/csmarshall/gluetun-monitor/compare/v2.7.2...v2.7.3) (2026-10-26)


### Fixed

* **deps:** rebuild on updated python:3.14-slim base (sha256:35caba83af2fe6da9a5d922f9b0156f21d1246a48278c58a08bd253303ba42e8) ([9bf9e76](https://github.com/csmarshall/gluetun-monitor/commit/9bf9e76fa0446b7d8fd0710b5a490d22b3048d07))


### Dependencies

* bump ruff from 0.16.10 to 0.17.0 ([#195](https://github.com/csmarshall/gluetun-monitor/issues/195)) ([abf9cce](https://github.com/csmarshall/gluetun-monitor/commit/abf9ccee4c9ec975b12f56cf350dda47185780b0))
* bump ruff from 0.17.0 to 0.17.1 ([#196](https://github.com/csmarshall/gluetun-monitor/issues/196)) ([e77c164](https://github.com/csmarshall/gluetun-monitor/commit/e77c164413321473664fc0fd311896a852a99b66))

## [2.7.2](https://github.com/csmarshall/gluetun-monitor/compare/v2.7.1...v2.7.2) (2026-10-12)


### Fixed

* **deps:** rebuild on updated python:3.14-slim base (sha256:a2b82f3c48559aa0a8446d9af49826b6e2b2016f4cd2afabfe6013ec53729170) ([2b8a3f6](https://github.com/csmarshall/gluetun-monitor/commit/2b8a3f650a7fe99d2bcc8f34605c47d5e721b0c3))


### Dependencies

* bump mypy from 2.3.1 to 2.4.0 ([#192](https://github.com/csmarshall/gluetun-monitor/issues/192)) ([0b1700a](https://github.com/csmarshall/gluetun-monitor/commit/0b1700a1638b421433d9b227e3c5ccf23511829c))
* bump ruff from 0.16.9 to 0.16.10 ([#190](https://github.com/csmarshall/gluetun-monitor/issues/190)) ([f31dddc](https://github.com/csmarshall/gluetun-monitor/commit/f31dddc9115f84d9301b98aca06efa090ad431e3))

## [2.7.1](https://github.com/csmarshall/gluetun-monitor/compare/v2.7.0...v2.7.1) (2026-10-05)


### Fixed

* **deps:** rebuild on updated python:3.14-slim base (sha256:c3e521df8b2b498a7a682e7e18676771cb80c6b75b8699af886b2d554ce40151) ([41f89c1](https://github.com/csmarshall/gluetun-monitor/commit/41f89c18c1090768295fda092e9b62ad985949bb))

## [2.7.0](https://github.com/csmarshall/gluetun-monitor/compare/v2.6.7...v2.7.0) (2026-10-02)


### Added

* **monitor:** per-dependent app-level (HTTP status) checks (ADR-0018) ([#188](https://github.com/csmarshall/gluetun-monitor/issues/188)) ([bd7ccfc](https://github.com/csmarshall/gluetun-monitor/commit/bd7ccfc48b3dcce2d7b85d1d11de6b2a33c3a773))


### Fixed

* **ci:** bump pip-tools 7.5.3 -&gt; 7.6.1 for pip 26 compatibility ([#169](https://github.com/csmarshall/gluetun-monitor/issues/169)) ([1ed9d0b](https://github.com/csmarshall/gluetun-monitor/commit/1ed9d0b7913e5c82bbe81803deabf992faef8db2))
* **deps:** rebuild on updated python:3.14-slim base (sha256:51dafde81dbdb6ebde285137a295cf18a47ca95234fe388a343719cb97305b3d) ([504f44b](https://github.com/csmarshall/gluetun-monitor/commit/504f44b8db4726c84e78c3b9034b93a814d3820d))
* **deps:** rebuild on updated python:3.14-slim base (sha256:caaf356f40667c496d405780745b9ac25771c189a51dfcc42430d531ea09f8a2) ([30165f1](https://github.com/csmarshall/gluetun-monitor/commit/30165f15952d4c01d3d8d5022f538c69ac6efd0f))
* **deps:** rebuild on updated python:3.14-slim base (sha256:cad9a2c871761c413caa6fdd6441c783451e740a48aaeba60ae62a8b53525ef6) ([a7dfd28](https://github.com/csmarshall/gluetun-monitor/commit/a7dfd28c5302e192e855ab02bc560e486f5842ef))
* **deps:** rebuild on updated python:3.14-slim base (sha256:cae66f2ef0ec51a9891263eeee7f987dacf0a9879e8aa9353d5606e0530619a5) ([c6541ce](https://github.com/csmarshall/gluetun-monitor/commit/c6541ce0eabf400edd3221fd3bcece822a30e533))
* **deps:** rebuild on updated python:3.14-slim base (sha256:ce40764625a4ff50df3548277632e7f96c4e77fe75fa848aae9885476e7df5a4) ([861c7cd](https://github.com/csmarshall/gluetun-monitor/commit/861c7cd6bf36063f4356972d8d447bf4fe252fcc))
* drop a remembered dependent when its NetworkMode no longer shares gluetun's netns ([#174](https://github.com/csmarshall/gluetun-monitor/issues/174)) ([433d9b3](https://github.com/csmarshall/gluetun-monitor/commit/433d9b3425310f9ab91aa5a9ded08e88256c2abc))


### Dependencies

* bump apprise from 1.12.0 to 1.13.1 ([#178](https://github.com/csmarshall/gluetun-monitor/issues/178)) ([21db658](https://github.com/csmarshall/gluetun-monitor/commit/21db6589a7be2274441068ef2d6ae25869b433c8))
* bump mypy from 2.3.0 to 2.3.1 ([#172](https://github.com/csmarshall/gluetun-monitor/issues/172)) ([0015a01](https://github.com/csmarshall/gluetun-monitor/commit/0015a018b42b8ea1cefd798baa17e7ab16d2950a))
* bump ruff from 0.16.2 to 0.16.3 ([#168](https://github.com/csmarshall/gluetun-monitor/issues/168)) ([5efe6c7](https://github.com/csmarshall/gluetun-monitor/commit/5efe6c7e6fa35045e62ef8850b637e909447a73f))
* bump ruff from 0.16.3 to 0.16.4 ([#173](https://github.com/csmarshall/gluetun-monitor/issues/173)) ([e7ccead](https://github.com/csmarshall/gluetun-monitor/commit/e7ccead7be762cc4126ce1ddb68b986edb0dc8ca))
* bump ruff from 0.16.4 to 0.16.5 ([#175](https://github.com/csmarshall/gluetun-monitor/issues/175)) ([f2c93f5](https://github.com/csmarshall/gluetun-monitor/commit/f2c93f55bac747a2118c9e3fc235b84a47174deb))
* bump ruff from 0.16.5 to 0.16.6 ([#179](https://github.com/csmarshall/gluetun-monitor/issues/179)) ([631b821](https://github.com/csmarshall/gluetun-monitor/commit/631b821cc7bc64ddb35cee70216561cf7e880b2d))
* bump ruff from 0.16.6 to 0.16.7 ([#180](https://github.com/csmarshall/gluetun-monitor/issues/180)) ([00834b9](https://github.com/csmarshall/gluetun-monitor/commit/00834b9e2040ab0f5a89500ae4e2a9aa5bcb6513))
* bump ruff from 0.16.7 to 0.16.8 ([#185](https://github.com/csmarshall/gluetun-monitor/issues/185)) ([50c9332](https://github.com/csmarshall/gluetun-monitor/commit/50c93329afeedb1d5d44e08f41898f0a462720ab))
* bump ruff from 0.16.8 to 0.16.9 ([#187](https://github.com/csmarshall/gluetun-monitor/issues/187)) ([e6b5d0d](https://github.com/csmarshall/gluetun-monitor/commit/e6b5d0d3f7eaac5817a767bc0967a0da303d02f4))


### CI / tooling

* bump docker/build-push-action from 7.3.0 to 7.4.0 ([#184](https://github.com/csmarshall/gluetun-monitor/issues/184)) ([febd588](https://github.com/csmarshall/gluetun-monitor/commit/febd58848c6c62649191b1859dbc49cf196fd407))
* bump docker/setup-buildx-action from 4.2.0 to 4.3.0 ([#170](https://github.com/csmarshall/gluetun-monitor/issues/170)) ([bb40425](https://github.com/csmarshall/gluetun-monitor/commit/bb40425a4f6ce97845bf6f45b0d79a78fe2f699d))
* bump docker/setup-buildx-action from 4.3.0 to 4.4.1 ([#183](https://github.com/csmarshall/gluetun-monitor/issues/183)) ([cbdb28d](https://github.com/csmarshall/gluetun-monitor/commit/cbdb28d8c3bd1af8d209bd177e98f2a134d565fe))
* bump docker/setup-qemu-action from 4.2.0 to 4.3.0 ([#177](https://github.com/csmarshall/gluetun-monitor/issues/177)) ([fa69452](https://github.com/csmarshall/gluetun-monitor/commit/fa694528f84636613b3717cc758dd288a51e02b9))
* bump docker/setup-qemu-action from 4.3.0 to 4.4.0 ([#182](https://github.com/csmarshall/gluetun-monitor/issues/182)) ([a7c6eb9](https://github.com/csmarshall/gluetun-monitor/commit/a7c6eb9abb5a1b449947fb57780172391aea8198))

## [2.6.7](https://github.com/csmarshall/gluetun-monitor/compare/v2.6.6...v2.6.7) (2026-08-10)


### Dependencies

* bump ruff from 0.16.1 to 0.16.2 ([#161](https://github.com/csmarshall/gluetun-monitor/issues/161)) ([6d8e60a](https://github.com/csmarshall/gluetun-monitor/commit/6d8e60a3fb7b6a845caa07cb1f57f3f1c55204b6))

## [2.6.6](https://github.com/csmarshall/gluetun-monitor/compare/v2.6.5...v2.6.6) (2026-08-10)


### Fixed

* **deps:** rebuild on updated python:3.14-slim base (sha256:a7fb1e634c4a578f9e0bd6327f11a3cde11b7a9395f48e24360c0988bcc5c2bc) ([e90135e](https://github.com/csmarshall/gluetun-monitor/commit/e90135e013fc018f8b53126ba3fc9df3a86981d1))

## [2.6.5](https://github.com/csmarshall/gluetun-monitor/compare/v2.6.4...v2.6.5) (2026-07-27)


### Fixed

* **deps:** rebuild on updated python:3.14-slim base (sha256:cea0e6040540fb2b965b6e7fb5ffa00871e632eef63719f0ea54bca189ce14a6) ([8b96e19](https://github.com/csmarshall/gluetun-monitor/commit/8b96e191a898d4051a2957fdaa017e4e007281e9))
* log how long a failing probe took ([#150](https://github.com/csmarshall/gluetun-monitor/issues/150)) ([0103fdf](https://github.com/csmarshall/gluetun-monitor/commit/0103fdf52fe4389a907fdc618a54c29af2e622ed))


### Dependencies

* bump ruff from 0.15.21 to 0.15.22 ([#154](https://github.com/csmarshall/gluetun-monitor/issues/154)) ([a6425dd](https://github.com/csmarshall/gluetun-monitor/commit/a6425ddb272777fdb762b9fa212c62bb1d6fdc8f))


### CI / tooling

* bump actions/checkout from 7.0.0 to 7.0.1 ([#152](https://github.com/csmarshall/gluetun-monitor/issues/152)) ([142329d](https://github.com/csmarshall/gluetun-monitor/commit/142329d7dd4115e985804b54fc12348ba333a6b6))
* bump actions/setup-python from 6.3.0 to 7.0.0 ([#153](https://github.com/csmarshall/gluetun-monitor/issues/153)) ([a9c90d7](https://github.com/csmarshall/gluetun-monitor/commit/a9c90d79bcf4097ce349e6833565ee8044fa1095))

## [2.6.4](https://github.com/csmarshall/gluetun-monitor/compare/v2.6.3...v2.6.4) (2026-07-13)


### Fixed

* never count an unprobeable dependent as healthy ([#147](https://github.com/csmarshall/gluetun-monitor/issues/147)) ([#148](https://github.com/csmarshall/gluetun-monitor/issues/148)) ([4609091](https://github.com/csmarshall/gluetun-monitor/commit/46090915e777bc6be294392154db5622eba53f29))

## [2.6.3](https://github.com/csmarshall/gluetun-monitor/compare/v2.6.2...v2.6.3) (2026-07-13)


### Dependencies

* bump docker from 7.1.0 to 7.2.0 ([#145](https://github.com/csmarshall/gluetun-monitor/issues/145)) ([4eccba1](https://github.com/csmarshall/gluetun-monitor/commit/4eccba1319c4e83d6f53527680187a582c24890e))
* bump mypy from 2.1.0 to 2.3.0 ([#143](https://github.com/csmarshall/gluetun-monitor/issues/143)) ([e8d9ace](https://github.com/csmarshall/gluetun-monitor/commit/e8d9ace5adc8f870ffd5dc2d48db1357e7fe2210))
* bump ruff from 0.15.20 to 0.15.21 ([#144](https://github.com/csmarshall/gluetun-monitor/issues/144)) ([d37f2ea](https://github.com/csmarshall/gluetun-monitor/commit/d37f2eab617693c358bfa9ed9a555eb9c06072a7))


### CI / tooling

* **release:** add workflow_dispatch to release-please ([13206a6](https://github.com/csmarshall/gluetun-monitor/commit/13206a69e616ed3aab78e08649f8efadfcbacafe))

## [2.6.2](https://github.com/csmarshall/gluetun-monitor/compare/v2.6.1...v2.6.2) (2026-07-08)


### Fixed

* **tunables:** gate suggestions on recent evidence; drop dead histogram.merge ([#25](https://github.com/csmarshall/gluetun-monitor/issues/25)) ([#141](https://github.com/csmarshall/gluetun-monitor/issues/141)) ([90964d9](https://github.com/csmarshall/gluetun-monitor/commit/90964d9ddd8b46644fce2a4c303ec4f5f958034f))

## [2.6.1](https://github.com/csmarshall/gluetun-monitor/compare/v2.6.0...v2.6.1) (2026-07-08)


### Fixed

* **monitor:** never restart the tunnel over a probe that could not run ([#137](https://github.com/csmarshall/gluetun-monitor/issues/137)) ([#138](https://github.com/csmarshall/gluetun-monitor/issues/138)) ([c795631](https://github.com/csmarshall/gluetun-monitor/commit/c7956311e8f4e11f07fb4db09ebd56ff13823c9b))

## [2.6.0](https://github.com/csmarshall/gluetun-monitor/compare/v2.5.2...v2.6.0) (2026-07-08)


### Added

* **notify:** dependent-flapping advisory — escalate a chronically-remediated dependent ([#45](https://github.com/csmarshall/gluetun-monitor/issues/45)) ([#136](https://github.com/csmarshall/gluetun-monitor/issues/136)) ([4ea6260](https://github.com/csmarshall/gluetun-monitor/commit/4ea62607853b81949c9fed1cacfd2239f734bced))


### CI / tooling

* **deps:** resolve requirements.lock under the runtime Python + audit it ([#82](https://github.com/csmarshall/gluetun-monitor/issues/82)) ([#131](https://github.com/csmarshall/gluetun-monitor/issues/131)) ([4f98ad9](https://github.com/csmarshall/gluetun-monitor/commit/4f98ad9f584b4388f215ba05555e662a9b78dd5b))
* single-source the Python version from the Dockerfile ([#82](https://github.com/csmarshall/gluetun-monitor/issues/82) follow-up) ([#134](https://github.com/csmarshall/gluetun-monitor/issues/134)) ([058d422](https://github.com/csmarshall/gluetun-monitor/commit/058d422d260323525bd0c39fa363513d3845e5a1))

## [2.5.2](https://github.com/csmarshall/gluetun-monitor/compare/v2.5.1...v2.5.2) (2026-07-07)


### Fixed

* **nits:** [#91](https://github.com/csmarshall/gluetun-monitor/issues/91) remainder — drift digest validation, formatter/fsync/histogram hardening ([#128](https://github.com/csmarshall/gluetun-monitor/issues/128)) ([fcbe44b](https://github.com/csmarshall/gluetun-monitor/commit/fcbe44bd0ad337f10f4b54ee790e20bc63de15b6))


### Performance

* **dependents:** discover from the list payload, not an inspect per container ([#91](https://github.com/csmarshall/gluetun-monitor/issues/91)) ([#129](https://github.com/csmarshall/gluetun-monitor/issues/129)) ([cbf5eca](https://github.com/csmarshall/gluetun-monitor/commit/cbf5eca721fd36223b569d6c67d3b3a23be9a537))

## [2.5.1](https://github.com/csmarshall/gluetun-monitor/compare/v2.5.0...v2.5.1) (2026-07-07)


### Fixed

* four correctness bugs from the backlog ([#83](https://github.com/csmarshall/gluetun-monitor/issues/83), [#84](https://github.com/csmarshall/gluetun-monitor/issues/84), [#85](https://github.com/csmarshall/gluetun-monitor/issues/85), [#88](https://github.com/csmarshall/gluetun-monitor/issues/88)) ([#118](https://github.com/csmarshall/gluetun-monitor/issues/118)) ([452749f](https://github.com/csmarshall/gluetun-monitor/commit/452749fb388bbc595603bfa95476ffdf5dd66a6b))
* **security:** sanitize reflected strings — control chars in logs, creds in URLs ([#86](https://github.com/csmarshall/gluetun-monitor/issues/86)) ([#120](https://github.com/csmarshall/gluetun-monitor/issues/120)) ([8f70952](https://github.com/csmarshall/gluetun-monitor/commit/8f709522f7e1f0b8df8e30c779ae56c4e89da2ea))

## [2.5.0](https://github.com/csmarshall/gluetun-monitor/compare/v2.4.0...v2.5.0) (2026-07-07)


### Added

* **monitor:** stream probe results as they land, with (n/total) progress ([#123](https://github.com/csmarshall/gluetun-monitor/issues/123)) ([#124](https://github.com/csmarshall/gluetun-monitor/issues/124)) ([f062e5f](https://github.com/csmarshall/gluetun-monitor/commit/f062e5fa95ba074254ae6a72ab68f30c48e5f67a))

## [2.4.0](https://github.com/csmarshall/gluetun-monitor/compare/v2.3.0...v2.4.0) (2026-07-07)


### Added

* **notify:** opt-in advisory-site reachability alert (activity tier) ([#116](https://github.com/csmarshall/gluetun-monitor/issues/116)) ([2996f1b](https://github.com/csmarshall/gluetun-monitor/commit/2996f1bf7919f4dab164ed4e8c19ac0fd57454fa))

## [2.3.0](https://github.com/csmarshall/gluetun-monitor/compare/v2.2.4...v2.3.0) (2026-07-07)


### Added

* **sites:** per-site |role= — advisory sites that never gate a restart ([#110](https://github.com/csmarshall/gluetun-monitor/issues/110)) ([#111](https://github.com/csmarshall/gluetun-monitor/issues/111)) ([d66ae79](https://github.com/csmarshall/gluetun-monitor/commit/d66ae797888cb6210c4bf35273df8aa7c067641f))


### Fixed

* watchdog robustness hardening from adversarial review (2 HIGH + 3 MED) ([#112](https://github.com/csmarshall/gluetun-monitor/issues/112)) ([8971fa8](https://github.com/csmarshall/gluetun-monitor/commit/8971fa8fec9503891cc315117d20e2c99814b327))

## [2.2.4](https://github.com/csmarshall/gluetun-monitor/compare/v2.2.3...v2.2.4) (2026-07-07)


### Fixed

* **monitor:** escalate wedged dependents — distinct alert with runbook, capped retry backoff ([#98](https://github.com/csmarshall/gluetun-monitor/issues/98)) ([#104](https://github.com/csmarshall/gluetun-monitor/issues/104)) ([adb9b03](https://github.com/csmarshall/gluetun-monitor/commit/adb9b0359b294969a0859b025acbef45ff4676f3))
* **monitor:** hold gluetun-unrecovered until observed recovery ([#106](https://github.com/csmarshall/gluetun-monitor/issues/106)) ([#109](https://github.com/csmarshall/gluetun-monitor/issues/109)) ([f85c79f](https://github.com/csmarshall/gluetun-monitor/commit/f85c79fd5e7a0157b26b5c28b960930792752f4e))


### Dependencies

* bump apprise from 1.11.0 to 1.12.0 ([#105](https://github.com/csmarshall/gluetun-monitor/issues/105)) ([21475bb](https://github.com/csmarshall/gluetun-monitor/commit/21475bb9a32c199334a0ae3a9aa2a9e0acb8ce91))

## [2.2.3](https://github.com/csmarshall/gluetun-monitor/compare/v2.2.2...v2.2.3) (2026-07-02)


### Fixed

* **monitor:** never treat recreate-parked containers as dependents ([#97](https://github.com/csmarshall/gluetun-monitor/issues/97)) ([#103](https://github.com/csmarshall/gluetun-monitor/issues/103)) ([0f79836](https://github.com/csmarshall/gluetun-monitor/commit/0f79836ac166fd653b58444d1da72bd697b0db40))
* **monitor:** persist dependent memory; adopt orphans of former gluetun ids ([#97](https://github.com/csmarshall/gluetun-monitor/issues/97)) ([#101](https://github.com/csmarshall/gluetun-monitor/issues/101)) ([755b242](https://github.com/csmarshall/gluetun-monitor/commit/755b24266362b716cb5e2e14acc8ed457b8640c3))

## [2.2.2](https://github.com/csmarshall/gluetun-monitor/compare/v2.2.1...v2.2.2) (2026-07-02)


### Fixed

* **advisory:** evaluate the flaky-site advisory every loop, not only on breaches ([#75](https://github.com/csmarshall/gluetun-monitor/issues/75)) ([#95](https://github.com/csmarshall/gluetun-monitor/issues/95)) ([013cc3f](https://github.com/csmarshall/gluetun-monitor/commit/013cc3f7302edef5076255fddc216f2880280748))
* **alerts:** hold active alerts on aborted loops; notify when gluetun is down ([#74](https://github.com/csmarshall/gluetun-monitor/issues/74)) ([#94](https://github.com/csmarshall/gluetun-monitor/issues/94)) ([401b4af](https://github.com/csmarshall/gluetun-monitor/commit/401b4afef92779e0d62bc080d4d7070bdcad573b))
* **endpoint:** bound the log fetch behind get_endpoint_info ([#78](https://github.com/csmarshall/gluetun-monitor/issues/78)) ([#100](https://github.com/csmarshall/gluetun-monitor/issues/100)) ([9333394](https://github.com/csmarshall/gluetun-monitor/commit/933339486824ec47db583c9a14c3ab0a9ddbc706))
* **probe:** size the Docker transport from effective per-URL timeouts ([#77](https://github.com/csmarshall/gluetun-monitor/issues/77)) ([#99](https://github.com/csmarshall/gluetun-monitor/issues/99)) ([ebb89d9](https://github.com/csmarshall/gluetun-monitor/commit/ebb89d96951617711da428109a68b1d6eec7ed53))
* **recreate:** close the destructive remove→create window ([#76](https://github.com/csmarshall/gluetun-monitor/issues/76)) ([#96](https://github.com/csmarshall/gluetun-monitor/issues/96)) ([674479a](https://github.com/csmarshall/gluetun-monitor/commit/674479a53b7eb6d9550b38e32c5a3a38175afd78))
* **sites:** never let a bad sites.conf entry crash or halt monitoring ([#73](https://github.com/csmarshall/gluetun-monitor/issues/73)) ([#92](https://github.com/csmarshall/gluetun-monitor/issues/92)) ([d33ea06](https://github.com/csmarshall/gluetun-monitor/commit/d33ea0601427aeb9397f79144f86f54917959667))


### Dependencies

* bump ruff from 0.15.18 to 0.15.20 ([#72](https://github.com/csmarshall/gluetun-monitor/issues/72)) ([fa8e7cf](https://github.com/csmarshall/gluetun-monitor/commit/fa8e7cf6b0ad626e77f19dab56a7537e19ba29db))

## [2.2.1](https://github.com/csmarshall/gluetun-monitor/compare/v2.2.0...v2.2.1) (2026-06-29)


### Fixed

* **deps:** rebuild on updated python:3.14-slim base (sha256:b877e50bd90de10af8d82c57a022fc2e0dc731c5320d762a27986facfc3355c1) ([d75ad2d](https://github.com/csmarshall/gluetun-monitor/commit/d75ad2d602f3514343bcef57b27576191fe3eb0d))

## [2.2.0](https://github.com/csmarshall/gluetun-monitor/compare/v2.1.4...v2.2.0) (2026-06-22)


### Added

* **sites:** per-URL probe tunables + --suggest-tunables doctor ([#62](https://github.com/csmarshall/gluetun-monitor/issues/62)) ([d5a474e](https://github.com/csmarshall/gluetun-monitor/commit/d5a474e99a951385ead43a984172c19afe92793c))


### Fixed

* **dependents:** confirm-before-strike on a single DNS-BROKEN ([#61](https://github.com/csmarshall/gluetun-monitor/issues/61)) ([#63](https://github.com/csmarshall/gluetun-monitor/issues/63)) ([9ff8865](https://github.com/csmarshall/gluetun-monitor/commit/9ff8865aacb24bed2cc326190815fb511b69de04))


### Dependencies

* bump pytest from 9.0.3 to 9.1.0 ([#66](https://github.com/csmarshall/gluetun-monitor/issues/66)) ([07d3f2e](https://github.com/csmarshall/gluetun-monitor/commit/07d3f2ef0af3e1f475e72d759843579769824895))
* bump pytest from 9.1.0 to 9.1.1 ([#69](https://github.com/csmarshall/gluetun-monitor/issues/69)) ([5342e49](https://github.com/csmarshall/gluetun-monitor/commit/5342e49daf2d575fcc5d28a7201aff9f8fd408ed))
* bump ruff from 0.15.16 to 0.15.17 ([#65](https://github.com/csmarshall/gluetun-monitor/issues/65)) ([c201196](https://github.com/csmarshall/gluetun-monitor/commit/c2011966b684050c60138bc022b5fe1d13f1f7f6))
* bump ruff from 0.15.17 to 0.15.18 ([#68](https://github.com/csmarshall/gluetun-monitor/issues/68)) ([7d427bb](https://github.com/csmarshall/gluetun-monitor/commit/7d427bbc8e0152880f2cf5e119581dcf5f7d965f))


### CI / tooling

* bump actions/checkout from 6 to 7 ([#67](https://github.com/csmarshall/gluetun-monitor/issues/67)) ([50f1d0d](https://github.com/csmarshall/gluetun-monitor/commit/50f1d0dd15f14c8daa3c99eb5936da4b10b56d55))

## [2.1.4](https://github.com/csmarshall/gluetun-monitor/compare/v2.1.3...v2.1.4) (2026-06-15)


### Fixed

* **deps:** rebuild on updated python:3.14-slim base (sha256:44dd04494ee8f3b538294360e7c4b3acb87c8268e4d0a4828a6500b1eff50061) ([16c2c58](https://github.com/csmarshall/gluetun-monitor/commit/16c2c58161ecbf85803605ee072538f1c7e57450))

## [2.1.3](https://github.com/csmarshall/gluetun-monitor/compare/v2.1.2...v2.1.3) (2026-06-08)


### CI / tooling

* bump googleapis/release-please-action from 4 to 5 ([#57](https://github.com/csmarshall/gluetun-monitor/issues/57)) ([32b7388](https://github.com/csmarshall/gluetun-monitor/commit/32b7388f76bc17ff120b4ee1097847902e21d38b))
* skip auto-assign for Dependabot PRs (restricted token 403s; they self-assign) ([#58](https://github.com/csmarshall/gluetun-monitor/issues/58)) ([e2b959d](https://github.com/csmarshall/gluetun-monitor/commit/e2b959d9cda8329faf86d8c15b672769f42664c0))

## [2.1.2](https://github.com/csmarshall/gluetun-monitor/compare/v2.1.1...v2.1.2) (2026-06-06)


### CI / tooling

* weekly base-image drift check — auto-rebuild stable on base security patches (ADR-0013, [#26](https://github.com/csmarshall/gluetun-monitor/issues/26)) ([#53](https://github.com/csmarshall/gluetun-monitor/issues/53)) ([8976e50](https://github.com/csmarshall/gluetun-monitor/commit/8976e50a877a23ca1491a9f01c54db86fefa54b7))

## [2.1.1](https://github.com/csmarshall/gluetun-monitor/compare/v2.1.0...v2.1.1) (2026-06-05)


### CI / tooling

* drop Python 3.13, go 3.14-only ([#52](https://github.com/csmarshall/gluetun-monitor/issues/52)) ([6ca58a4](https://github.com/csmarshall/gluetun-monitor/commit/6ca58a4e80eed358c5a6ec6e857d39c4da0f655d))
* fix YAML parse error in auto-merge-release (quote the label if-expr) ([#51](https://github.com/csmarshall/gluetun-monitor/issues/51)) ([b27b1ce](https://github.com/csmarshall/gluetun-monitor/commit/b27b1ce18b169f6144b7d4966bcc9c19b0482b19))
* hashed runtime lockfile for deterministic, integrity-checked image builds (ADR-0013, [#26](https://github.com/csmarshall/gluetun-monitor/issues/26)) ([#47](https://github.com/csmarshall/gluetun-monitor/issues/47)) ([b5054d9](https://github.com/csmarshall/gluetun-monitor/commit/b5054d9d81da0ecc9235986215711d26c1c7e0a5))
* release-please foundation — accumulating Release PR (ADR-0013, [#26](https://github.com/csmarshall/gluetun-monitor/issues/26)) ([#48](https://github.com/csmarshall/gluetun-monitor/issues/48)) ([3c72f6f](https://github.com/csmarshall/gluetun-monitor/commit/3c72f6fba70a341fde79174ab99f213a16965119))
* rolling :edge channel + SLSA provenance/SBOM on images (ADR-0013, [#26](https://github.com/csmarshall/gluetun-monitor/issues/26)) ([#46](https://github.com/csmarshall/gluetun-monitor/issues/46)) ([58252e8](https://github.com/csmarshall/gluetun-monitor/commit/58252e83ebbb1647212e06ae16862f9f28401f58))
* wire release-please into the pipeline — Release-PR authorship auto-merge + release.yml reconcile (ADR-0013) ([#50](https://github.com/csmarshall/gluetun-monitor/issues/50)) ([17d958b](https://github.com/csmarshall/gluetun-monitor/commit/17d958b157aa879f4461bee1490e85c89f52e89d))

## [Unreleased]

### Added
- Rolling **`:edge`** image tag — rebuilt on every push to `main` (bleeding edge, not
  guaranteed stable; see `docs/VERSIONING.md`), plus an addressable `:edge-<sha>` per
  build. Decoupled from releases: `:latest`/`:MAJOR` still move only on a cut release.
- Published images now carry **SLSA provenance + an SBOM** attestation — a supply-chain
  trail (and the source the planned base-image drift check will read). (ADR-0013)

### CI / tooling
- The image now installs runtime deps from a fully-pinned, **hashed `requirements.lock`**
  (pip-compile) instead of resolving them at build time — a deterministic,
  integrity-checked dependency tree and a stable Python layer for the planned drift
  check. A CI guard fails if the lock's direct pins fall out of sync with
  `pyproject.toml`, so a dep bump can never silently miss the image. (ADR-0013)

## [2.1.0] - 2026-06-05

### Added
- **Opt-in notification layer (#22, ADR-0010/0011/0012).** Set `APPRISE_URLS` to push
  events out-of-band via [Apprise](https://github.com/caronc/apprise) (100+ backends:
  ntfy/Discord/Telegram/email/webhook/…). Unset = disabled (drop-in, no behavior
  change). `gluetun-monitor --notify-test` verifies your config.
  - **One dial, `NOTIFY_LEVEL`** (default `attention`), cumulative and keyed on
    actionability: `attention` (only when you must act — failed recovery/remediation,
    refused start, flaky-site advisory) → `recovery` (self-healed incidents) →
    `activity` (non-fault changes) → `all` (firehose).
  - **Per-loop rollup:** a cycle's events are grouped into one digest, colored by the
    most-urgent tier — no storms from a fast restarter.
  - **Edge-triggered lifecycle:** an ongoing problem announces once, reminds every
    `NOTIFY_REPEAT_INTERVAL` loops (default `0` = once), and emits a resolve when it
    clears (or a "no longer monitored" note if its subject was removed). State
    persists to `NOTIFY_STATE_FILE` across monitor restarts.
  - Best-effort (Tenet 7): sent off the loop bounded by `NOTIFY_TIMEOUT`, failures
    swallowed; URLs never logged; startup logs exactly what you signed up for.

### CI / tooling
- Pinned dev toolchain in `requirements-dev.txt` (ruff/mypy/pytest/pytest-cov),
  installed by CI for reproducible runs and tracked per-release by Dependabot (#23).
- Scoped Dependabot auto-merge: low-risk bumps (dev tooling + github-actions,
  patch/minor only) auto-merge **after** the full matrix passes; majors, the
  runtime `docker` lib, and Docker base-image bumps still require human review (#23).
- `pip-audit` now upgrades build tooling (pip/setuptools/wheel) before scanning, so
  a fresh advisory against the runner's own bundled pip can't fail the build on
  something we don't ship; only our real dependency tree gates CI.
- Real-daemon integration test + CI job (#24): drives the actual `DockerPyClient`
  (exec/inspect/restart + the non-destructive recreate, asserting a dependent's
  volume data survives) against a live `dockerd`, so a docker-py regression turns CI
  red. The unit job now deselects the `integration` marker.
- Promoted the runtime `docker` lib into Dependabot auto-merge (patch/minor), now
  that the real-daemon job (a required check) gates it. Pinned `docker==7.1.0` in
  `pyproject.toml` so the image build is reproducible and Dependabot tracks it
  per-release; majors (8.x) still require a human.
- `apprise` ships pinned (`==1.11.0`) and validated by a real-library localhost-sink
  test (a required check), so it joins `docker` as an auto-merge-eligible prod dep
  (patch/minor); majors still require a human (#22).

### Dependencies
- Bump `ruff` 0.15.15 → 0.15.16 (auto-merged).
- Bump `dependabot/fetch-metadata` v2 → v3 (Node 24 runtime; outputs unchanged).

## [2.0.1] - 2026-06-04

### Changed
- Image base bumped to **python:3.14-slim**; CI now tests the supported range on a
  **3.13 + 3.14 matrix** (we declare `requires-python >=3.13`). Behavior-compatible.

### Security
- Strip control characters from the country/city parsed out of gluetun's endpoint
  logs before logging them (#30). That geo string comes from a third-party
  IP-getter, so control chars / ANSI escapes in a malicious response could
  otherwise reach the log file (cosmetic terminal-injection); Unicode place names
  are preserved.

### CI / tooling
- Dependabot now tracks the `pip` ecosystem; CI gained a `pip-audit` step;
  `actions/setup-python` bumped to v6.

### Docs
- Clarified the `sites.conf` live-reload contract (#33): "re-read every loop"
  reloads reliably only for **in-place** edits; with a single-file bind mount, an
  editor/tool that saves via rename replaces the inode and the container keeps
  reading the old file until `--force-recreate`. Documented the workaround and the
  **directory-mount** option (`./config:/config`) for guaranteed live-reload.
- Documented the probe-method contract (#34): `wget --spider` is a HEAD request
  (GET fallback only on HEAD-hostile servers; the body is never downloaded).
- README "How It Works" is now a mermaid flowchart (looping back to the start);
  the env-var table rows link down to their Variable Details.
- Pinned the `:latest` contract in VERSIONING.md (`latest=auto`; EOL/older-major
  patches never claim `:latest`).

## [2.0.0] - 2026-06-03

### Changed
- **Reimplemented in Python** (docker-py SDK) — see
  [ADR-0007](docs/adr/0007-reimplement-in-python.md). The connectivity test is
  unchanged in behavior (still `wget --spider` from inside gluetun's netns, same
  exit-code map); the rewrite is about making the now-complex orchestration
  testable. A characterization/differential suite pins the v1.x bash contract and
  the Python port matches it green.
- Image base is now `python:3.13-slim` (docker-py talks the Docker API directly;
  the `docker` CLI is no longer needed in the image). The socket-proxy
  permissions are unchanged (`CONTAINERS`/`POST`/`EXEC`).
- DEBUG logs are now gated behind `LOG_LEVEL` (default `INFO`); the v1.x log
  format is otherwise byte-for-byte preserved.

### Added
- **Dependent-aware health (issue #20).** The monitor no longer reports healthy
  when dependents (`network_mode: service:gluetun`) are stranded loopback-only
  after a gluetun restart/recreate. Each loop it interface-checks every dependent
  and runs a per-dependent connectivity + DNS viability probe (one shuffled
  resolvable name per dependent). See ADR-0004 / ADR-0006.
- **Self-healing for stranded dependents.** Same-instance strand → `docker
  restart`; gluetun recreated under it (id changed) → **non-destructive
  recreate** (volumes preserved, including anonymous volumes). See ADR-0005.
- New env vars: `DEPENDENT_CONTAINER_FAILURES` (default = `FAIL_THRESHOLD`),
  `MAX_PARALLEL_CHECKS` (default 6), `AUTO_RECREATE` (default on),
  `DNS_WAIT_TIMEOUT` (default 30), `LOG_LEVEL` (default `INFO`),
  `DEPENDENT_VIABILITY` (default on; `0` = interface/strand check only, no L7
  probe), `DEPENDENT_VIABILITY_SAMPLES` (default 1; sites each dependent tests per
  loop — `N` or `-1` for all), `MAX_JITTER_MS` (default 0; opt-in per-dispatch jitter),
  `DRY_RUN` (default off; observe-only — detect + log intended actions but never
  restart/recreate, for soak-testing alongside an active monitor),
  `WGET_TRIES` (default 1; attempts per `wget` probe), `LOG_MAX_BYTES` /
  `LOG_BACKUP_COUNT` (log rotation), and `LOG_FILE` (log path; also always to stdout).
- **One standardized `TIMEOUT` (and `WGET_TRIES`) across every probe** — the same
  per-request timeout/retries now apply identically to gluetun's site tests, the
  dependent-container viability `wget`, and the post-restart DNS-readiness probe
  (which previously hard-coded a 5 s timeout). Set `TIMEOUT=10` once and it reaches
  the `wget` run *inside* the dependents too.
- **`SITES` env var** — comma-separated test URLs, **unioned** (de-duplicated)
  with `sites.conf`, for config-via-env parity with the other knobs. Either
  source works; at least one site total is required. `sites.conf` is re-read each
  loop (live-editable); `SITES` is fixed at startup.
- **`EXCLUDE_CONTAINERS` env var** — comma-separated denylist of containers to
  never manage. Filters auto-discovery and subtracts from an explicit list. On
  overlap with `DEPENDENT_CONTAINERS`, exclude wins with a warning ("first, do no
  harm"); an exclude name matching nothing warns (likely typo).
- **Startup warning for stranded orphans** — a running container whose netns
  parent no longer exists (likely a dependent recreate-stranded before the
  monitor started) is logged at WARN with a pointer to `DEPENDENT_CONTAINERS`. It
  is not auto-recreated — an orphan whose parent is gone can't be confirmed as a
  gluetun dependent (Tenet 1).
- **Persistent per-site stats + flaky-site advisory** ([ADR-0008](docs/adr/0008-persistent-site-stats-and-advisory.md)).
  A human-readable JSON sidecar (`STATS_FILE`, default `/logs/site-stats.json`,
  best-effort, survives restarts) records per test site: total polls/failures
  (→ rate), failure episodes + average episode length, gluetun restarts triggered,
  and last-good/last-failure timestamps. When one site dominates the recent
  gluetun restarts the monitor logs a once-per-episode **flaky-site advisory**
  ("X of the last Y restarts were this site over the last <window> — review it").
  By design it still applies the cheap restart fix and escalates to a human rather
  than auto-suppressing the site. Per-site metrics also include the **longest
  failure streak**, a **failure-reason breakdown** (dns/tls/timeout/connection/
  http-error/other), **response-latency** of successful polls (avg/min/max +
  **p50/p90/p99**), and **restart-effectiveness** (fraction of a site's restarts
  that actually cleared it — a site-vs-VPN signal). A top-level **`monitor`**
  section records monitor-wide totals (version, uptime, total loops, accumulated
  runtime, cumulative gluetun restarts / dependent remediations / advisories).
  The file is written
  every loop, crash/power-loss-safely (temp file + fsync + atomic rename), and a
  site removed from `sites.conf` is pruned after `STATS_RETENTION_DAYS` (default
  90). Knobs: `ADVISORY_WINDOW`, `ADVISORY_MIN_RESTARTS`, `ADVISORY_DOMINANCE`,
  `STATS_RETENTION_DAYS`.
- **`gluetun-monitor-stats` command** — a read-only operator command (shipped in
  the image, `docker exec gluetun-monitor gluetun-monitor-stats`) that renders the
  stats sidecar as a per-site matrix (latency percentiles, failure rate,
  restart-effectiveness) plus monitor-wide totals. Sortable (`--sort`), with a
  `--json` mode for jq/dashboards. Reads the same file via the same code the
  monitor uses, so the numbers always match; touches no Docker API.
- **All-time latency percentiles** alongside the recent window. A per-site
  bounded **histogram** (DDSketch-style, [ADR-0009](docs/adr/0009-all-time-latency-histogram.md))
  records every successful poll's latency for the site's whole life — within 5%
  relative error at a few dozen buckets/site — so you get a *lifetime* baseline,
  not just the last 200 samples (the recent ring). Exact count/avg/min/max are
  kept too. View it with `gluetun-monitor-stats --lifetime`; `--json` includes both
  windows. Survives restarts (mergeable bucket counts) and is best-effort like the
  rest of the sidecar.
- **Concise, consistent per-loop log grammar.** Each line reads
  `[<role>:<name>] <dim> <verdict>: <target> (<detail>) [tool] [n/threshold → action]`.
  The dimension is `link` (the L3 interface/route check, shown *before* the
  connectivity test) or `reach` (DNS + connectivity), unifying the gateway site
  test and the dependent viability test under one greppable verb; the verdict is
  `ok` / `fail` / `stranded` / `?`. Healthy lines omit the failure counter (a
  failing one shows e.g. `[2/2 → restart]`), and the detail is the bare proof
  (`HTTP 200`, `bad address`) rather than a redundant restatement. Every line is
  tagged with the container's role + name — `[gateway:<gluetun>]` (site tests, run
  through the tunnel) or `[dependent:<name>]`.
- **Log files are rotated** so the watchdog can't fill its own disk: the `/logs`
  file is size-capped (`LOG_MAX_BYTES` ≈10 MB × `LOG_BACKUP_COUNT` 5; `0`
  disables). The compose example also caps the Docker/stderr stream
  (`logging: max-size/max-file`), which Docker does *not* rotate on its own.
- **Log files are rotated** so the watchdog can't fill its own disk: the `/logs`
  file is size-capped (`LOG_MAX_BYTES` ≈10 MB × `LOG_BACKUP_COUNT` 5; `0`
  disables). The compose example also caps the Docker/stderr stream
  (`logging: max-size/max-file`), which Docker does *not* rotate on its own.

### Fixed
- **Per-dependent viability no longer false-fails on busybox-wget dependents.**
  The probe classified results by GNU wget's exit codes (0/6/8 = responded), but
  dependent containers commonly run **busybox wget** (linuxserver/Alpine images),
  which returns exit 1 for any HTTP error response — so a harmless 404/403 from a
  dependent was misread as a failure (and could trigger a spurious restart).
  Classification is now HTTP-response-first and, for dependents, keys on **DNS
  resolution** only: any HTTP response or a resolved-but-unreached site counts as
  viable; only a real DNS-resolution failure does not (dependents share gluetun's
  netns, so DNS is the sole per-container fault — strands are caught by the
  interface check). Failures now log wget's actual reason instead of a bare
  "Generic error".
- **Portable DNS validation via a getaddrinfo cascade** (`wget → getent → ping`)
  so the check survives a dependent lacking any one tool, and resolves the way
  the application does (nslookup/dig are excluded — they bypass nsswitch/libc and
  can lie). When a container has *no* usable resolver tool (e.g. distroless), DNS
  is reported **UNVALIDATED** — logged once, falling back to the interface check,
  rather than silently passing.

### Security & robustness
- **Optional non-root via `PUID`/`PGID`** (LinuxServer.io-style). Set them and the
  entrypoint chowns `/logs` and drops privileges to that uid/gid — no manual chown.
  Unset, the container runs as **root, exactly like v1**, so the upgrade stays
  drop-in (running non-root is recommended, not required). The real privilege is
  the Docker API it talks to, not its in-container uid. (Direct socket mount +
  non-root: use Docker's `user:` + `group_add` — the privilege drop resets
  supplementary groups; the socket-proxy path needs nothing.)
- **Site entries can no longer be turned into command-line options.** A
  `sites.conf` / `SITES` entry like `--directory-prefix=/etc` was appended bare to
  `wget`/`getent`/`ping`; GNU wget would parse it as a flag (and could write files
  inside a probed container). Exec arg-lists now place a `--` end-of-options guard
  before the URL/host, and parsing drops leading-dash / hostless entries with a
  startup warning.
- **Numeric config dials are range-validated.** Parseable-but-nonsensical values
  are now fatal rather than silently creating bugs: `TIMEOUT=0` (infinite wget),
  `WGET_TRIES=0`, `CHECK_INTERVAL=0` (busy loop), `FAIL_THRESHOLD=0`,
  `ADVISORY_DOMINANCE>1` (never fires), `DEPENDENT_VIABILITY_SAMPLES=0`, etc.
  Documented sentinels stay valid (`STATS_RETENTION_DAYS=0` = keep forever,
  `LOG_MAX_BYTES=0` = no rotation, `DEPENDENT_VIABILITY_SAMPLES=-1` = all).
- **Thread-safe site shuffle.** Dependents are probed in a thread pool; the
  load-bearing per-dependent site shuffle now draws from the RNG under a lock, so
  concurrent probes can't interleave and bias it.
- **A corrupt stats sidecar can never crash startup** — any malformed shape
  (wrong top-level/`sites`/`monitor` type, truncation, garbage) is tolerated and
  the monitor starts fresh, honoring the best-effort contract.

### Changed (behavior)
- **Configuration is now validated; bad config is fatal (exit non-zero) instead
  of guessed around.** A malformed env value (bad int/bool/`LOG_LEVEL`), no
  testable sites (neither `sites.conf` nor `SITES`), or an explicit
  `DEPENDENT_CONTAINERS` naming a container that doesn't exist, all cause the
  monitor to refuse to start. v1 silently defaulted / warned-and-skipped / ran
  green-while-testing-nothing; these are now loud, fatal misconfigurations. Sane
  defaults still mean an *unset* var just uses its default — only a *set-but-bad*
  value is fatal. (`DEPENDENT_CONTAINERS=auto` discovering zero is not an error.)

### Migration
- **v1 (the bash implementation, image `:1`) is end-of-life; move to v2.** The
  upgrade is a drop-in config change: same env vars/defaults, same
  `sites.conf`/`logs` paths, same socket-proxy permissions
  (`CONTAINERS`/`POST`/`EXEC`). In the common case you change only the image tag.
- Recommended tag for production is **`:2`** (all v2.x patches, no surprise
  major); `:latest` floats; `:1` stays as the rollback anchor (one-step rollback:
  repin `:1`).
- Two behavior changes to expect: (1) v2 **heals dependents by default**
  (restart/recreate, volumes preserved) — set `AUTO_RECREATE=0` and/or
  `DEPENDENT_VIABILITY=0` to stay conservative; (2) **bad config is now fatal** —
  an empty `sites.conf`, a malformed env value, or an explicit
  `DEPENDENT_CONTAINERS` naming a missing container will refuse to start with a
  clear error (v1 tolerated these silently).

## [1.1.1] - 2026-05-16

### Fixed
- Quotes in VPN endpoint location strings no longer crash the monitor
  (`xargs: unmatched single quote`). Whitespace trimming now uses a pure-bash
  `trim` helper instead of `xargs`, which interprets quotes as shell quoting.
  Affects any region containing an apostrophe, e.g.
  `Provence-Alpes-Cote-d'Azur`. (#17)

## [1.0.0] - 2025-12-12

### Added
- Initial release
- Multi-site parallel connectivity testing through Gluetun
- Auto-discovery of dependent containers via Docker socket
- Automatic Gluetun restart on connectivity failure (forces new VPN endpoint)
- Automatic restart of dependent containers after recovery
- VPN endpoint logging (IP, country, city, server)
- Configurable failure threshold before restart
- DNS stabilization wait after Gluetun restart
- Connectivity verification before restarting dependents
- Smart failure detection (HTTP 4xx/5xx = VPN working, network errors = failure)
- Comprehensive documentation (README, DEVELOPMENT.md)
- Docker Compose deployment
- MIT License

### Technical Details
- Pure bash implementation (no external dependencies beyond Docker CLI)
- Parallel site testing using background jobs
- Uses wget --spider for memory-efficient header-only requests
- Docker socket integration for container management
- Shellcheck clean
