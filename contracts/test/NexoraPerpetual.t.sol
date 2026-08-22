// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;
import "forge-std/Test.sol";
import "../src/NexoraPerpetual.sol";
contract NexoraPerpetualTest is Test {
    NexoraPerpetual public perp;
    address public user = address(0x1234);
    bytes32 public dummyZkHash = keccak256("ZK_VERIFIED_RISK_SCORE_38");
    function setUp() public {
        perp = new NexoraPerpetual(250000);
        vm.prank(user);
        perp.depositSimulation(10000);
    }

    function testDeposit() public view {
        assertEq(perp.getBalance(user), 10000);
    }

    function testOpenPositionSuccess() public {
        vm.prank(user);
        perp.openPosition(2000, 2, 2, 20, dummyZkHash);
        assertEq(perp.getBalance(user), 8000);
        NexoraPerpetual.Position memory pos = perp.getPosition(user);
        assertTrue(pos.active);
        assertEq(pos.positionSize, 4000);
        assertEq(pos.entryPrice, 250000);
    }

    function testLeverageRejection() public {
        vm.expectRevert("Requested leverage exceeds risk limit");
        vm.prank(user);
        perp.openPosition(2000, 3, 2, 20, dummyZkHash);
    }

    function testLiquidationAfterCrash() public {
        vm.prank(user);
        perp.openPosition(2000, 2, 2, 20, dummyZkHash);
        perp.updatePrice(100000);
        assertTrue(perp.checkLiquidation(user));
        perp.liquidate(user);
        NexoraPerpetual.Position memory pos = perp.getPosition(user);
        assertFalse(pos.active);
    }
}